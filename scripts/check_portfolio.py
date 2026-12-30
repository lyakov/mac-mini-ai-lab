"""Score generated answers to the synthetic portfolio programming task.

Usage, from the repository root:

    python3 scripts/check_portfolio.py answer-one.py answer-two.py

The request, recorded results and permitted imports are in
docs/thinkpad-local-models.md.

WARNING: this script executes generated code with your user permissions. The
screening is a limited static check that catches some obvious problems. It can
be bypassed. It is not a security sandbox. The time limit does not restrict
memory, files, network access or other side effects. Read the code first. Do
not run untrusted code on a computer that holds sensitive files or credentials.

Exit status: 0 if every answer passed every case, 1 if any case failed,
2 if any answer could not be scored.
"""
import ast
import contextlib
import io
import json
import pathlib
import re
import secrets
import subprocess
import sys
import types

# Standard library modules an answer may import. Others are not scored.
PERMITTED = {"__future__", "bisect", "calendar", "collections", "copy", "csv",
             "dataclasses", "datetime", "decimal", "enum", "fractions",
             "functools", "heapq", "io", "itertools", "math", "numbers",
             "operator", "re", "statistics", "string", "textwrap", "typing"}
# Built-in functions an answer may not use.
REFUSED_BUILTINS = {"open", "exec", "eval", "compile", "input", "breakpoint",
                    "globals", "locals", "vars", "getattr", "setattr",
                    "delattr", "exit", "quit"}
# Names refused as attributes or imports, including aliased imports.
# Ordinary methods such as re.compile stay available.
REFUSED_MEMBERS = {"open", "open_code", "FileIO", "sys", "_sys", "os", "_os",
                   "_io", "_thread", "_locale", "modules", "builtins", "bltns",
                   "importlib", "import_module", "inspect", "linecache",
                   "tokenize", "attrgetter", "methodcaller", "eval", "exec"}
ALLOWED_DUNDER = {"__name__", "__init__", "__post_init__", "__doc__"}
TIME_LIMIT = 15
ORIGINAL_CASES = 18
HEAD = "project_id,name,pm,status,percent_complete,due_date,last_update,rag\n"
TODAY = "2027-01-15"
OK = "2027-01-14"  # a recent last_update


def f(pid, name, *codes):
    return {"project_id": pid, "name": name, "findings": list(codes)}


CASES = [
    ("Healthy project gives no findings",
     f"P1,Alpha,Lena,Active,50,2027-03-01,{OK},Green\n", []),
    ("Header only gives an empty list", "", []),
    ("Missing PM: blank and TBD",
     f"P1,Alpha,,Active,50,2027-03-01,{OK},Green\nP2,Beta, tbd ,Active,50,2027-03-01,{OK},Green\n",
     [f("P1", "Alpha", "NO_PM"), f("P2", "Beta", "NO_PM")]),
    ("Overdue, but not when due today or finished",
     f"P1,Alpha,Lena,Active,50,2027-01-14,{OK},Red\nP2,Beta,Lena,Active,50,2027-01-15,{OK},Red\n"
     f"P3,Gamma,Lena,Active,100,2027-01-01,{OK},Red\n",
     [f("P1", "Alpha", "OVERDUE")]),
    ("Stale after 14 days, not on day 14",
     "P1,Alpha,Lena,Active,50,2027-03-01,2027-01-01,Green\nP2,Beta,Lena,Active,50,2027-03-01,2026-12-31,Green\n"
     "P3,Gamma,Lena,Active,50,2027-03-01,,Green\n",
     [f("P2", "Beta", "STALE"), f("P3", "Gamma", "STALE")]),
    ("On Hold projects are never stale",
     "P1,Alpha,Lena, on hold ,50,2027-03-01,2026-06-01,Amber\n", []),
    ("Green while overdue is a mismatch",
     f"P1,Alpha,Lena,Active,50,2027-01-02,{OK}, green \n", [f("P1", "Alpha", "OVERDUE", "RAG_MISMATCH")]),
    ("Closed and cancelled projects are ignored",
     "P1,Alpha,,closed,50,2026-01-01,,Green\nP2,Beta,, CANCELLED ,50,2026-01-01,,Green\n", []),
    ("Both date formats work",
     "P1,Alpha,Lena,Active,50,1/2/2027,1/14/2027,Red\nP2,Beta,Lena,Active,50,12/1/2027,1/14/2027,Green\n",
     [f("P1", "Alpha", "OVERDUE")]),
    ("Percent sign and percent errors",
     f"P1,Alpha,Lena,Active,100%,2027-01-01,{OK},Green\nP2,Beta,Lena,Active,120,2027-03-01,{OK},Green\n"
     f"P3,Gamma,Lena,Active,half,2027-03-01,{OK},Green\nP4,Delta,Lena,Active,,2027-03-01,{OK},Green\n",
     [f("P2", "Beta", "BAD_DATA"), f("P3", "Gamma", "BAD_DATA"), f("P4", "Delta", "BAD_DATA")]),
    ("Bad percent does not hide an overdue project",
     f"P1,Alpha,Lena,Active,half,2027-01-02,{OK},Red\n", [f("P1", "Alpha", "BAD_DATA", "OVERDUE")]),
    ("Impossible dates are bad data; blank due date is fine",
     f"P1,Alpha,Lena,Active,50,2027-02-30,{OK},Green\nP2,Beta,Lena,Active,50,,{OK},Green\n"
     "P3,Gamma,Lena,Active,50,2027-03-01,soon,Green\n",
     [f("P3", "Gamma", "BAD_DATA", "STALE"), f("P1", "Alpha", "BAD_DATA")]),
    ("Duplicates: latest update wins",
     f"P1,Alpha,,Active,50,2027-03-01,{OK},Green\nP1,Alpha,Lena,Active,50,2027-03-01,2027-01-10,Green\n",
     [f("P1", "Alpha", "NO_PM")]),
    ("Duplicates: latest row closed removes the project",
     f"P1,Alpha,,Active,50,2027-03-01,2027-01-10,Green\nP1,Alpha,,Closed,100,2027-03-01,{OK},Green\n", []),
    ("Duplicates: later row wins a tie",
     f"P1,Old name,,Active,50,2027-03-01,{OK},Green\nP1,New name,,Active,50,2027-03-01,{OK},Green\n",
     [f("P1", "New name", "NO_PM")]),
    ("Names with commas",
     f'P1,"Permits, Phase 2",,Active,50,2027-03-01,{OK},Green\n', [f("P1", "Permits, Phase 2", "NO_PM")]),
    ("All findings, in the right order",
     "P1,Alpha,TBD,Active,150,2027-01-01,2026-12-01,Green\n",
     [f("P1", "Alpha", "NO_PM", "BAD_DATA", "OVERDUE", "STALE", "RAG_MISMATCH")]),
    ("Most findings first, then project ID as text",
     f"P9,Nine,,Active,50,2027-03-01,{OK},Green\nP10,Ten,,Active,50,2027-03-01,{OK},Green\n"
     f"P2,Two,,Active,50,2027-01-02,{OK},Red\n",
     [f("P2", "Two", "NO_PM", "OVERDUE"), f("P10", "Ten", "NO_PM"), f("P9", "Nine", "NO_PM")]),
    # Cases below were added after two reviews. They follow the original 18.
    ("Duplicates: a valid date beats a later row with an invalid date",
     "P1,Alpha,,Active,50,2027-03-01,2027-01-10,Green\nP1,Alpha,Lena,Active,50,2027-03-01,soon,Green\n",
     [f("P1", "Alpha", "NO_PM")]),
    ("Duplicates: a valid date beats an earlier row with an invalid date",
     "P1,Alpha,Lena,Active,50,2027-03-01,soon,Green\nP1,Alpha,,Active,50,2027-03-01,2027-01-10,Green\n",
     [f("P1", "Alpha", "NO_PM")]),
    ("Duplicates: a valid date beats a row with a blank date, in either order",
     "P1,Alpha,,Active,50,2027-03-01,2027-01-10,Green\nP1,Alpha,Lena,Active,50,2027-03-01,,Green\n"
     "P2,Beta,Lena,Active,50,2027-03-01,,Green\nP2,Beta,,Active,50,2027-03-01,2027-01-10,Green\n",
     [f("P1", "Alpha", "NO_PM"), f("P2", "Beta", "NO_PM")]),
    ("Duplicates: blank and invalid dates tie, so the later row wins",
     "P1,Alpha,Lena,Active,50,2027-03-01,soon,Green\nP1,Alpha,,Active,50,2027-03-01,,Green\n"
     "P2,Beta,,Active,50,2027-03-01,,Green\nP2,Beta,Lena,Active,50,2027-03-01,soon,Green\n",
     [f("P1", "Alpha", "NO_PM", "STALE"), f("P2", "Beta", "BAD_DATA", "STALE")]),
    ("Duplicates: dates compare as dates across both formats",
     "P1,Alpha,,Active,50,2027-03-01,1/12/2027,Green\nP1,Alpha,Lena,Active,50,2027-03-01,2027-01-09,Green\n",
     [f("P1", "Alpha", "NO_PM")]),
    ("Negative percentages are bad data; zero is valid",
     f"P1,Alpha,Lena,Active,-1,2027-03-01,{OK},Green\nP2,Beta,Lena,Active,-5%,2027-03-01,{OK},Green\n"
     f"P3,Gamma,Lena,Active,0,2027-03-01,{OK},Green\n",
     [f("P1", "Alpha", "BAD_DATA"), f("P2", "Beta", "BAD_DATA")]),
    ("Decimal percentages: 100.0 is finished, 99.5 is not",
     f"P1,Alpha,Lena,Active,100.0,2027-01-01,{OK},Red\nP2,Beta,Lena,Active,99.5,2027-01-01,{OK},Red\n",
     [f("P2", "Beta", "OVERDUE")]),
    ("The today value changes overdue and stale results",
     "P1,Alpha,Lena,Active,50,2028-06-01,2028-05-30,Red\nP2,Beta,Lena,Active,50,2028-07-01,2028-05-01,Red\n",
     [f("P1", "Alpha", "OVERDUE"), f("P2", "Beta", "STALE")], "2028-06-02"),
    ("Spaces around IDs, names, dates and percentages are removed",
     "  P1  ,  Alpha  , Lena , Active , 50 , 2027-01-02 , 2027-01-14 , Red \n",
     [f("P1", "Alpha", "OVERDUE")]),
    ("Duplicate IDs match after spaces are removed",
     f"P1,Alpha,,Active,50,2027-03-01,2027-01-10,Green\n P1 ,Alpha,Lena,Active,50,2027-03-01,{OK},Green\n", []),
    ("NaN and infinite percentages are bad data",
     f"P1,Alpha,Lena,Active,NaN,2027-01-02,{OK},Red\nP2,Beta,Lena,Active,inf,2027-03-01,{OK},Green\n"
     f"P3,Gamma,Lena,Active,-inf,2027-03-01,{OK},Green\nP4,Delta,Lena,Active,nan%,2027-03-01,{OK},Green\n",
     [f("P1", "Alpha", "BAD_DATA", "OVERDUE"), f("P2", "Beta", "BAD_DATA"),
      f("P3", "Gamma", "BAD_DATA"), f("P4", "Delta", "BAD_DATA")]),
    ("Percentages just outside 0 to 100 are bad data",
     f"P1,Alpha,Lena,Active,100.5,2027-03-01,{OK},Green\nP2,Beta,Lena,Active,-0.5,2027-03-01,{OK},Green\n",
     [f("P1", "Alpha", "BAD_DATA"), f("P2", "Beta", "BAD_DATA")]),
    ("A last update after today is not stale",
     "P1,Alpha,Lena,Active,50,2027-06-01,2027-03-01,Green\n", []),
    ("Slash dates are month first, so month 13 is invalid",
     f"P1,Alpha,Lena,Active,50,13/1/2027,{OK},Green\n", [f("P1", "Alpha", "BAD_DATA")]),
    ("An older closed row does not remove a newer active row",
     f"P1,Alpha,Lena,Closed,100,2027-03-01,2027-01-10,Green\nP1,Alpha,,Active,50,2027-03-01,{OK},Green\n",
     [f("P1", "Alpha", "NO_PM")]),
    ("On Hold projects still get every finding except stale",
     "P1,Alpha,,On Hold,half,2027-01-02,2026-06-01,Green\n",
     [f("P1", "Alpha", "NO_PM", "BAD_DATA", "OVERDUE", "RAG_MISMATCH")]),
]


def load_source(path):
    """Return Python source, taken from a Markdown code block if necessary."""
    text = pathlib.Path(path).read_text(encoding="utf-8-sig", errors="replace")
    try:
        ast.parse(text)
        return text
    except (SyntaxError, ValueError):
        pass
    blocks = re.findall(r"```(?:python|py)?[ \t]*\r?\n(.*?)```", text, re.S | re.I)
    for block in blocks:
        if "review_projects" in block:
            return block
    return text


def refused_member(name):
    dunder = name.startswith("__") and name.endswith("__")
    return name in REFUSED_MEMBERS or (dunder and name not in ALLOWED_DUNDER)


def imported_names(tree):
    """Map names bound by top-level 'from' imports to their line numbers."""
    names = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            for alias in node.names:
                names.setdefault(alias.asname or alias.name, node.lineno)
    return names


def screening_problem(tree):
    """Return why an answer will not be run, or None. Limited static check."""
    imported = imported_names(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules, names = [a.name for a in node.names], []
        elif isinstance(node, ast.ImportFrom):
            modules, names = [node.module or "."], [a.name for a in node.names]
        else:
            modules, names = [], []
        for module in modules:
            if module.split(".")[0] not in PERMITTED:
                return f"it imports '{module}', which is not on the permitted list"
        for name in names:
            if name == "*" or refused_member(name):
                return f"it imports the name '{name}'"
        if isinstance(node, ast.Name):
            # A permitted import such as 'from re import compile' replaces the
            # built-in from that line on, unless the name is later deleted.
            replaced = (node.id in imported and node.lineno > imported[node.id]
                        and not isinstance(node.ctx, ast.Del))
            if node.id in REFUSED_BUILTINS and not replaced:
                return f"it uses '{node.id}'"
            if refused_member(node.id) and node.id.startswith("__"):
                return f"it uses '{node.id}'"
        if isinstance(node, ast.Attribute) and refused_member(node.attr):
            return f"it uses '.{node.attr}'"
    return None


def defines_function(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "review_projects":
            return True
        if isinstance(node, ast.Name) and node.id == "review_projects" and isinstance(node.ctx, ast.Store):
            return True
    return False


def structure_problem(result):
    """Return how a result breaks the requested return type, or None.

    Subclasses such as OrderedDict are valid. Tuples are not lists.
    """
    if not isinstance(result, list):
        return f"returned {type(result).__name__}, not list"
    for item in result:
        if not isinstance(item, dict):
            return f"list contains {type(item).__name__}, not dict"
        if set(item) != {"project_id", "name", "findings"}:
            return f"dictionary has the wrong keys: {sorted(map(str, item))}"
        if not isinstance(item["project_id"], str) or not isinstance(item["name"], str):
            return "project_id and name must be text"
        if not isinstance(item["findings"], list) or not all(isinstance(c, str) for c in item["findings"]):
            return "findings must be a list of text"
    return None


def case_today(case):
    return case[3] if len(case) > 3 else TODAY


def run_one(path, index, token):
    """Child process: run one case and report it after a one-time token."""
    case = CASES[index]
    # Dataclasses and similar features look up their module by name.
    module = types.ModuleType("answer")
    sys.modules["answer"] = module
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(load_source(path), "answer.py", "exec", dont_inherit=True), module.__dict__)
        result = module.review_projects(HEAD + case[1], case_today(case))
    problem = structure_problem(result)
    report = {"problem": problem} if problem else {"result": result}
    print("\n" + token + json.dumps(report))


def judge(path, index):
    """Run one case. Return (passed, detail)."""
    token = secrets.token_hex(16)
    command = [sys.executable, "-I", "-B", str(pathlib.Path(__file__).resolve()),
               "--run", str(path), str(index), token]
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=TIME_LIMIT)
    except subprocess.TimeoutExpired:
        return False, f"stopped after {TIME_LIMIT} seconds"
    if done.returncode != 0:
        lines = done.stderr.strip().splitlines()
        return False, "error: " + (lines[-1] if lines else f"exit status {done.returncode}")
    reports = [line[len(token):] for line in done.stdout.splitlines() if line.startswith(token)]
    if len(reports) != 1:
        return False, "error: the function did not return a result"
    try:
        report = json.loads(reports[0])
    except json.JSONDecodeError:
        return False, "error: the result could not be read"
    if "result" not in report:
        return False, report.get("problem", "error: the result could not be read")
    return report["result"] == CASES[index][2], "got " + json.dumps(report["result"])


def score(path):
    """Score one answer. Return 0 for full marks, 1 for failures, 2 if not scored."""
    print(f"\n=== {pathlib.Path(path).name} ===")
    try:
        tree = ast.parse(load_source(path))
    except OSError as error:
        print(f"NOT SCORED. The file could not be read: {error.strerror}")
        return 2
    except (SyntaxError, ValueError) as error:
        print(f"SCORE 0 of {len(CASES)}. Not valid Python: {error}")
        return 1
    problem = screening_problem(tree)
    if problem:
        print(f"NOT SCORED, because {problem}. This does not mean the answer is wrong. Review it by hand.")
        return 2
    if not defines_function(tree):
        print(f"SCORE 0 of {len(CASES)}. There is no function named review_projects.")
        return 1
    passed = []
    for index, case in enumerate(CASES):
        good, detail = judge(path, index)
        passed.append(good)
        print(f"{'PASS' if good else 'FAIL'}  {case[0]}")
        if not good:
            print(f"      expected {json.dumps(case[2])}\n      {detail}")
    print(f"SCORE {sum(passed)} of {len(CASES)}")
    print(f"Original cases {sum(passed[:ORIGINAL_CASES])} of {ORIGINAL_CASES}. "
          f"Added cases {sum(passed[ORIGINAL_CASES:])} of {len(CASES) - ORIGINAL_CASES}.")
    return 0 if all(passed) else 1


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "--run":
        run_one(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1:
        sys.exit(max([score(answer) for answer in sys.argv[1:]]))
    else:
        print(__doc__)
