# pbms
Phase 0: Initial setup for CI/CD pipeline and Docker integration

## Claude Code plugins

`.claude/settings.json` registers three plugins. Claude Code asks you to trust and install them the first time you open the repo.

| Plugin | What it does | Hooks it runs |
| --- | --- | --- |
| [ponytail](https://github.com/DietrichGebert/ponytail) | "Lazy senior dev" mode: pushes for the simplest code that works (reuse, stdlib, no extra abstractions). Adds `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`. | Node scripts on session start, subagent start and every prompt. Its band writes a cost/token ledger to `~/.config/ponytail/band/`. An optional webhook (off by default) can send that row off the machine. |
| [impeccable](https://github.com/pbakaus/impeccable) | Frontend design skill: `/impeccable polish`, `audit`, `critique` and more, plus anti-pattern detection. | Runs a native binary on session start, after every Edit/Write, and at turn end. The binary is downloaded from the repo's GitHub releases and checked against a pinned SHA-256 list. |
| [superpowers](https://github.com/obra/superpowers) | Skills library: TDD, systematic debugging, planning, code review workflows. Installed from Anthropic's official marketplace. | A bash script on session start that only injects its intro skill as context. |

To turn one off locally, set it to `false` under `enabledPlugins` in `.claude/settings.local.json`.
