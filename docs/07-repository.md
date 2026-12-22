## 7. Start a separate local Git repository

Public repository from day one: lyakov/mac-mini-ai-lab. If already initialized on GitHub, clone it with gh repo clone lyakov/mac-mini-ai-lab and skip local initialization. If the directory exists inspect it first. Run this once in a new directory.

~~~sh
(
  set -e
  mkdir -p "$HOME/Developer"
  cd "$HOME/Developer"
  mkdir mac-mini-ai-lab
  cd mac-mini-ai-lab
  git init -b main
  mkdir -p docs scripts benchmarks prompts experiments decisions
  printf '# Mac mini AI Lab\n\nLocal inference and document research on Apple Silicon.\n' > README.md
  printf '%s\n' '.DS_Store' '.env*' '*.key' '*.pem' '*.gguf' '*.safetensors' 'private/' 'runs/' 'data/' '.venv/' > .gitignore
  printf '# Build log\n\nRecord date, change, evidence, outcome and next action.\n' > docs/build-log.md
  git add README.md .gitignore docs/build-log.md
  git diff --cached
)
~~~

Review the staged content and your author identity. Use your GitHub no-reply address if desired. If identity is missing, set git config user.name and git config user.email locally with your chosen values.

~~~sh
cd "$HOME/Developer/mac-mini-ai-lab" && git status
~~~

Only after checking the directory and staged files, run git commit -m "Start Mac mini lab build log". Copy this guide into docs after reviewing it. Empty folders do not appear in Git until they contain tracked files.

**Public first push.** Run gh auth login and gh auth status to verify the lyakov account. Check GitHub for an existing repository. If it exists, inspect it before proceeding and skip creation. Review git log -p --all, git ls-files and git remote -v locally. Keep credentials, serial numbers, personal files, model weights and raw logs outside the entire public history. Review author emails and data rights. From the reviewed project root, run the following only for a new repository.

~~~sh
gh repo create lyakov/mac-mini-ai-lab --public --source=. --remote=origin --push --description "Local AI research on Mac mini M6 with reproducible benchmarks, document workflows and TrashCan AI comparisons."
gh repo view lyakov/mac-mini-ai-lab --json url,visibility
~~~

Confirm PUBLIC and verify the files on GitHub.

Create milestones for hardware, inference, comparison, document workflow and recovery. For each issue record objective, inputs, exact procedure, expected result, measured result, evidence and remaining risks. Keep decisions in numbered records with date, alternatives and reason. Do not edit TrashCan AI to track this build.

### 7A. AI-assisted development and independent review

Alex owns scope, hardware changes, acceptance and publication. The three AI roles can work in sequence. The suggested tools below are interchangeable. Use a fresh reviewer session with access to the exact change and its base revision.

| Role | Suggested assignment | Output |
|---|---|---|
| Architect | Codex | Issue with expected behavior, constraints, acceptance tests and rollback |
| Developer | Claude Code | Focused change on a task branch, tests, updated documentation and evidence |
| Independent reviewer | Separate Codex session or another available assistant | Independent test results, findings by severity and a recommendation tied to a commit |

**First trial issue:** Verify that a missing AI-LAB volume stops a benchmark before any write. Use a simulated missing path and a temporary test directory. Do not disconnect a busy drive. The reviewer should also test a path that exists on the internal disk. A directory name alone cannot prove that the external volume is mounted.

#### Repository instructions

Use the following as the starting text for AGENTS.md at the repository root.

~~~markdown
# Mac Mini AI Lab working agreement

- Read the task, relevant guide sections and latest handoff. Confirm the branch and working tree before editing. Preserve unrelated changes.
- Work on one issue per branch. Keep the TrashCan AI repository unchanged.
- Use native macOS and standard-user permissions for routine work. Keep services on loopback. Never change disk formatting, encryption or account permissions as part of automated tests.
- Use synthetic fixtures. Keep secrets, raw chat logs, private documents and machine identifiers out of commits, prompts, public issues and handoffs.
- Record each check as passed, failed or untested. Include the command, environment and observed outcome. Syntax checks alone cannot verify M6 behavior.
- The implementation author cannot sign off on the same change. The reviewer reports findings without editing the submitted branch. Return defects to the developer, then review the revised commit.
- Leave merge, publication and physical hardware decisions to Alex unless explicitly delegated.
~~~

#### Review and handoff

1. The architect writes acceptance cases before implementation. Include one failure case and identify tests requiring the Mac.
2. The developer records the base and proposed commit IDs, changed files, commands run and known gaps. Keep unpublished changes local until authorized.
3. The reviewer compares the commits, checks the tests against the original issue and independently reruns safe checks in a clean checkout when available. Include an additional edge case. If access is limited, state exactly what was inspected. Never report a test as passed solely from another agent’s summary.
4. Alex runs outstanding hardware checks. The reviewer records unresolved risks and recommends acceptance, revision or further testing. Recheck after changes and record the final decision.
5. Save a sanitized handoff in docs/handoffs/ using a date and issue number. Keep private evidence outside Git. Start the next session by comparing the recorded revision with the current working tree.

~~~markdown
# Handoff for issue <number>
- Objective and acceptance criteria
- Current role and next role
- Branch, base commit, reviewed commit and uncommitted changes
- Decisions and reasons
- Files changed and safe reproduction steps
- Checks run, environment and observed results
- Independent findings and outstanding M6 checks
- Risks and rollback procedure
- Owner decision and publication status
- Next action
~~~
