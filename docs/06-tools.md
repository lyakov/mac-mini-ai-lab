## 6. Install the minimum toolchain

The lab installed Command Line Tools, Homebrew and fio early for the storage tests. Skip completed installations. The dedicated GitHub key, local clone and tool installation have been verified. The Mac has not yet pushed a commit.

Sign in with the administrator account. Use this account alone to maintain Homebrew. Run the following and finish the installer before continuing. If already installed, verify the path.

~~~sh
xcode-select --install
~~~

~~~sh
xcode-select -p
git --version
~~~

After Phase 5.1, switch to the standard account for section 7 (Phases 5.2–5.4). Return here using the administrator account after verifying the clone and ignore rules.

### Phase 5.5 · Homebrew and development tools

Get the current installation command directly from [Homebrew](https://brew.sh/). Review it and run it in Terminal. Follow its printed Next steps for your shell, then reopen Terminal. On native Apple Silicon expect /opt/homebrew.

~~~sh
brew --prefix
brew install llama.cpp uv gh
brew list --versions llama.cpp
llama-cli --version
llama-bench --help
llama-server --help
~~~

Save the version and confirm the flags below exist in this build. If tools are missing check the installer’s shell setup and brew info llama.cpp. Avoid installing multiple model managers before the baseline. Install optional tmux using the administrator account if needed. Never run sudo brew or give the standard research account write access to the Homebrew installation. See [Homebrew permissions](https://docs.brew.sh/FAQ).

Sign out and return to the standard research account. Run the following in Terminal. If the tools are missing in new windows, add the export line once to ~/.zprofile under the standard research account.

~~~sh
export PATH="/opt/homebrew/bin:$PATH"
command -v llama-cli llama-server llama-bench uv gh
llama-cli --version
~~~

Run the remaining research commands using the standard research account. If a binary fails, check its path and have the administrator repair the installation.
