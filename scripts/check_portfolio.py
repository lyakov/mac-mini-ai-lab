"""Score generated answers to the synthetic portfolio programming task.

Usage, from the repository root:

    python3 scripts/check_portfolio.py answer-one.py answer-two.py

The request and recorded results are in docs/thinkpad-local-models.md.

This script executes generated code. It first rejects imports outside a short
standard library list and common file or dynamic execution calls. It then runs
each case in a separate process with a time limit. These checks reduce risk.
They are not a security sandbox. Read the code before running it.
"""
import ast
import json
import pathlib
import re
import subprocess
import sys

SAFE = {"__future__", "collections", "csv", "dataclasses", "datetime", "functools",
        "io", "itertools", "math", "operator", "re", "typing"}
BLOCKED = {"open", "exec", "eval", "compile", "__import__", "input", "breakpoint",
           "globals", "locals", "vars", "getattr", "setattr", "delattr"}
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
]


def load_source(path):
    text = pathlib.Path(path).read_text(encoding="utf-8-sig", errors="replace")
    blocks = re.findall(r"```(?:python|py)?[ \t]*\r?\n(.*?)```", text, re.S | re.I)
    for block in blocks:
        if "def review_projects" in block:
            return block
    return text


def safety_problem(tree):
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [a.name.split(".")[0] for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [(node.module or "").split(".")[0]]
        for name in names:
            if name not in SAFE:
                return f"it imports '{name}'"
        if isinstance(node, ast.Name) and node.id in BLOCKED:
            return f"it uses '{node.id}'"
        if isinstance(node, ast.Attribute) and node.attr.startswith("__"):
            return f"it uses '{node.attr}'"
        if isinstance(node, ast.Attribute) and node.attr in {"open", "FileIO", "open_code"}:
            return f"it uses '{node.attr}'"
    return None


def run_one(path, index):
    """Child process: run one case and print the result as JSON."""
    scope = {"__name__": "answer"}
    exec(compile(load_source(path), "answer.py", "exec"), scope)
    result = scope["review_projects"](HEAD + CASES[index][1], TODAY)
    print("\n@@RESULT@@" + json.dumps(result, default=str))


def score(path):
    print(f"\n=== {pathlib.Path(path).name} ===")
    try:
        tree = ast.parse(load_source(path))
    except FileNotFoundError:
        print("File not found."); return
    except SyntaxError as error:
        print(f"0 of {len(CASES)}. Not valid Python: {error.msg}, line {error.lineno}"); return
    problem = safety_problem(tree)
    if problem:
        print(f"Not run, because {problem}. Review the code by hand."); return
    if not any(isinstance(n, ast.FunctionDef) and n.name == "review_projects" for n in tree.body):
        print(f"0 of {len(CASES)}. There is no function named review_projects."); return
    passed = 0
    for index, (title, _, expected) in enumerate(CASES):
        try:
            done = subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).resolve()), "--run", str(path), str(index)],
                                  capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
            if "@@RESULT@@" in done.stdout:
                got = json.loads(done.stdout.split("@@RESULT@@")[-1])
                detail = f"got {json.dumps(got)}"
            else:
                got = None
                lines = (done.stderr or "").strip().splitlines()
                detail = "error: " + (lines[-1] if lines else "no result")
        except subprocess.TimeoutExpired:
            got, detail = None, "stopped after 15 seconds"
        if got == expected:
            passed += 1
            print(f"PASS  {title}")
        else:
            print(f"FAIL  {title}\n      expected {json.dumps(expected)}\n      {detail}")
    print(f"SCORE {passed} of {len(CASES)}")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--run":
        run_one(sys.argv[2], int(sys.argv[3]))
    elif len(sys.argv) > 1:
        for answer in sys.argv[1:]:
            score(answer)
    else:
        print(__doc__)
