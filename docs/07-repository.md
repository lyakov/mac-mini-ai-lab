## 7. Clone and sync the existing GitHub repository

Complete Phase 5.1 in section 6 first. Run these steps as the standard research user on the Mac mini. The clone belongs on the internal SSD at `~/Projects/mac-mini-ai-lab`. Keep model files, datasets, documents and raw runs on `/Volumes/AI-LAB`.

### Phase 5.2 · GitHub identity

Check `whoami` and `git --version`. Use a dedicated, passphrase-protected GitHub key. Keep Windows administration keys separate. If either key file already exists, stop and inspect it before continuing.

~~~sh
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_github_lab -C "lab-github"
~~~

Register only the .pub file in GitHub Settings → SSH and GPG keys. Add this entry once to ~/.ssh/config, preserving existing entries.

~~~text
Host github-lab
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_github_lab
    IdentitiesOnly yes
~~~

Test with `ssh -T github-lab`. Compare any first-use fingerprint with [GitHub’s published fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints). Continue only when GitHub identifies the intended account.

### Phase 5.3 · Clone and verify

If the destination exists, inspect its contents and remote first. Preserve any local work. For a fresh clone run the following.

~~~sh
(
  set -e
  mkdir -p "$HOME/Projects"
  cd "$HOME/Projects"
  test ! -e mac-mini-ai-lab
  git clone git@github-lab:lyakov/mac-mini-ai-lab.git
  cd mac-mini-ai-lab
  git remote -v
  git status -sb
  git log -1 --oneline
)
~~~

Expect a clean main tracking origin/main and the latest published commit. Check the repository-local author name and email before committing. Choose a public-safe address.

### Phase 5.4 · Safeguards and session workflow

Inside the clone set repository-local identity with your chosen public name and GitHub-provided noreply address. Verify both with Git before publishing. Keep the output private.

~~~sh
git config --local user.name "YOUR PUBLIC NAME"
git config --local user.email "YOUR GITHUB NOREPLY ADDRESS"
git config --local user.useConfigOnly true
git config --local pull.ff only
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
~~~

Replace the two placeholders before running the commands. A successful fetch tests read access. Verify push access separately at an approved checkpoint.

From the clone, inspect .gitignore and run `git check-ignore -v .env sample.key sample.gguf runs/test.txt`. Expect all four examples to match. Keep recovery material and private data outside the clone. Return to section 6 for Phase 5.5.

At each session start, enter the clone and run `git status -sb`. If work is pending, preserve it and inspect the branch first. With a clean tree, run `git switch main` followed by `git pull --ff-only`. Stop on divergence. Create one topic branch per issue.

Review `git status` and `git diff`. Stage only named files with `git add -- <path>` after substituting the reviewed path. Inspect `git diff --cached`, run the checks and commit locally. At approved checkpoints run `git push -u origin HEAD` from the topic branch and verify the published commit. Keep commits and pushes manual.

Create milestones for hardware, inference, comparison, document workflow and recovery. For each issue record objective, inputs, exact procedure, expected result, measured result, evidence and remaining risks. Keep decisions in numbered records with date, alternatives and reason. Do not edit TrashCan AI to track this build.

### 7A. AI-assisted development and independent review

The project owner controls scope, hardware changes, acceptance and publication. The three AI roles can work in sequence. The suggested tools below are interchangeable. Use a fresh reviewer session with access to the exact change and its base revision.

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
- Leave merge, publication and physical hardware decisions to the project owner unless explicitly delegated.
~~~

#### Review and handoff

1. The architect writes acceptance cases before implementation. Include one failure case and identify tests requiring the Mac.
2. The developer records the base and proposed commit IDs, changed files, commands run and known gaps. Keep unpublished changes local until authorized.
3. The reviewer compares the commits, checks the tests against the original issue and independently reruns safe checks in a clean checkout when available. Include an additional edge case. If access is limited, state exactly what was inspected. Never report a test as passed solely from another agent’s summary.
4. The project owner runs outstanding hardware checks. The reviewer records unresolved risks and recommends acceptance, revision or further testing. Recheck after changes and record the final decision.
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
