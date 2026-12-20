# Getting more out of Claude Code, and spending fewer tokens doing it

A digest of Anthropic's own guidance, collected 20 December 2026 from the Claude Code docs, the Claude help center, Claude Academy, claude.com articles and the Anthropic engineering blog. The source list is at the end. Commands and version numbers change often, so check the live docs if something doesn't match what you see.

The guide has three parts, because they pull in slightly different directions:

1. Better results: getting Claude to do the right thing the first time.
2. Plan usage: stretching a Pro, Max or Ultra subscription.
3. Token usage: keeping each request small and cheap.

Most of the advice serves all three. A short, focused session with a clear check at the end gives better code and uses less quota.

## Part 1. Better results

### Give Claude a way to check its own work

Anthropic calls this the single most useful habit. Without a pass/fail check, Claude can only judge that the work looks done.

- Give it something that returns pass or fail: a test file, a build exit code, a linter, a diff script or a browser screenshot.
- Ask for evidence: the command it ran and the output, not just "all tests pass."
- `/goal "<condition>"` keeps Claude working until the condition holds, for example `/goal all tests in tests/auth pass and lint is clean`. Use it on long tasks where Claude might stop early or drift.
- `/verify` checks the work after Claude says it is done. `/code-review` runs a review in a fresh subagent that isn't biased toward code it just wrote.
- A Stop hook can refuse to let Claude finish until a check passes. Example in `.claude/settings.json`: `"command": "pnpm tsc --noEmit 1>&2 || exit 2"` under `hooks.Stop`. Exit code 2 blocks the stop and sends stderr back to Claude. The hook gives up after eight blocks in a row; `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` changes that.
- In review prompts, add "skip style." A reviewer asked to find problems will always find something.

### Plan before large changes

- Press Shift+Tab (or use `/plan` or `--plan`) to enter plan mode. Refine the plan, then let Claude execute.
- For changes touching more than two or three files, plan first or ask for the list of files and edits, and correct the list before any code changes.
- For a fuzzy feature, have Claude interview you until it can write `SPEC.md`, then build from the spec in a fresh session.
- One Claude can write the plan and a second can review it as a staff engineer would.
- If the work goes wrong, go back to plan mode instead of patching mid-stream.

### Write specific prompts

- Name the file, describe the symptom, and say what "fixed" looks like. "Add input validation to the login function in auth.ts" beats "improve the login code."
- Say "be ambitious" when you want edge cases, empty and error states, and natural follow-on work. Otherwise Claude builds the smallest thing that satisfies the request.
- Feed context directly: paste screenshots, or pipe output with `cat error.log | claude -p "what's going on here"`.
- Rich references beat descriptions. An HTML mockup usually works better than a paragraph about a design.
- Prompts from the power-user article: "Grill me on these changes and don't make a PR until I pass your test." "Prove to me this works." "Knowing everything you know now, scrap this and implement the elegant solution."

### Keep CLAUDE.md short and useful

- Start with `/init`, then trim. The memory guide says to stay under 200 lines.
- Before adding a line, ask two questions: could Claude find this by reading the code, and would it actually look? If both answers are yes, leave it out. Don't describe architecture or file layout; Claude reads the repo.
- What belongs there: test, typecheck and lint commands, how to run a single test file, places where the code misleads, undocumented decisions, and anything you have corrected twice.
- The help center's "two strikes" rule: add a note only the second time you correct Claude on the same thing.
- Every few weeks, read the whole file and delete stale notes.
- Personal preferences go in `CLAUDE.local.md`, added to `.gitignore`.
- Adding IMPORTANT or ALL CAPS rarely helps on current models. Shorten the file, or turn the rule into a hook.
- `/doctor` suggests cuts. `/doctor prompt-audit` flags outdated, missing-file or contradictory instructions.
- In large repos, layer the files: a root CLAUDE.md with pointers and critical gotchas, and a CLAUDE.md in each subdirectory for local conventions and that directory's test commands. Start Claude in the subdirectory you are working in.

### Use hooks for rules that must never bend

CLAUDE.md, prompts and skills are guidance. Hooks, deny rules and managed settings always apply.

- If you keep adding emphasis to a CLAUDE.md line and Claude still misses it, make it a hook.
- Auto-format on every edit: a `PostToolUse` hook with matcher `"Edit|Write"` running your formatter.
- Block edits to a folder such as `migrations/` with a `PreToolUse` hook that exits with code 2, or an `Edit(./migrations/**)` deny rule.
- Deny reading secrets: `Read(./.env)`, `Read(./secrets/**)`. Deny rules hold in every permission mode.
- Keep the set small. Forty hooks or deny rules usually means preferences have crept in.

### Move repeat workflows into skills and subagents

- Anything you do more than once a day can be a skill at `.claude/skills/<name>/SKILL.md`. Add `disable-model-invocation: true` to workflows with side effects so only you can start them.
- Scope rules to part of the repo with `.claude/rules/` and a `paths:` frontmatter list.
- Subagents live in `.claude/agents/`. A read-only reviewer needs only `tools: Read, Grep, Glob`.
- Append `/simplify` after changes to run parallel review agents for reuse, quality and efficiency.
- `/batch <change>` splits a big migration into units that run in separate worktrees, each opening its own PR.

### Run work in parallel

- Run 3 to 5 sessions at once, each in its own git worktree: `claude --worktree my_worktree` (add `--tmux` for its own tmux session).
- Name sessions with `claude --name "auth-refactor"` so you can find them again.
- `/btw` asks a side question while Claude works, without adding it to the history.

### Steer and recover

- Esc stops Claude mid-action. `/rewind`, or Esc twice on an empty prompt, rolls back code, conversation or both.
- After two failed corrections, run `/clear` and write one new prompt that includes what you learned.
- Checkpoints only cover files Claude edited with its own tools. Use git as well.

### Unattended runs

- Before letting Claude run alone: define done, give it a check, limit what it can touch, cap turns or spend (`--max-turns 20`, `--max-budget-usd`), and have a person sign off.
- Pre-approve tools with `--allowedTools "Read,Edit,Bash(git add *),Bash(git commit *)"` and use `--permission-mode dontAsk` to refuse anything unlisted.
- Try a scripted loop on three files before running it on the rest.

### Revisit your setup

- Review CLAUDE.md, hooks and skills every three to six months, and after each major model release.
- For Claude 5 models, Anthropic cut over 80% of Claude Code's own system prompt with no measurable loss on coding evals. Rules written to work around older models (forcing single-file refactors, heavy emphasis) can go.
- Look for conflicting instructions, such as "leave documentation as appropriate" in one place and "DO NOT add comments" in another.
- Replace rigid style rules with judgment, for example: "Write code that reads like the surrounding code: match its comment density, naming, and idiom."

## Part 2. Stretching a subscription

### How the limits work

- Pro and Max have a five-hour session limit and a weekly limit. Ultra has a weekly limit, and verified Ultra accounts have no five-hour limit. Max and Ultra also have a separate weekly limit for Fable.
- Claude (web, desktop, mobile) and Claude Code share the same limits, including Claude Code inside VS Code, Cursor and JetBrains.
- If you hit the five-hour limit mid-response, Claude may finish the current step ("Usage limit reached · wrapping up"). That allowance is small and counts toward your weekly limit.
- If `ANTHROPIC_API_KEY` is set in your shell, Claude Code bills the API key instead of your plan. Unset it if you meant to use the subscription.

### Watch where usage goes

- `/usage` shows a breakdown by behavior and recommends a change for anything above 10% of recent usage. Press `d` or `w` to switch between 24 hours and 7 days, and `f` to apply fixable recommendations.
- `/status` shows your remaining allocation. `/context` shows what is loaded right now.
- `/insights` writes a report of your recent sessions to `~/.claude/usage-data/report.html`.
- A status line that shows usage all the time (`/statusline`) helps you notice drift early.

### Match model and effort to the job

- Opus costs several times more per turn than Sonnet, and Sonnet more than Haiku. Running Opus on routine work is the fastest way to drain a limit.
- Opus for large refactors, hard debugging and architecture. Sonnet for well-scoped tasks. Haiku for renames, log lines, regex explanations, boilerplate and high-volume scripted runs.
- `/model opusplan` plans with Opus and executes with Sonnet.
- Effort sets how hard the model works, not what it knows. Start every task at the default. Lower it one level at a time on simple work until quality drops, then go back up one.
- Too little effort makes Claude stop early, and finishing the work costs more. Too much burns tokens and invents extra tasks. `max` "tends to overthink" on ordinary tasks, and it is session-only for that reason.
- If more effort doesn't fix a problem, change the model. When you change models, go back to the default effort.
- Set effort with `/effort <level>` (persists), `claude --effort low` (one run), `effortLevel` in settings, or `effort` in a skill's or subagent's frontmatter.

### When you hit a limit

- Wait for the reset, enable usage credits (`/usage-credits`), or use Console API credits for an intensive sprint.
- To keep spending inside the plan, decline the API-credit offer. To stop those prompts, run `claude auth logout`, then `claude auth login` with only your subscription account.
- Monthly API credits included with Max and Ultra can't be used in Claude Code.

## Part 3. Cutting token usage

### Why sessions get expensive

Every turn resends the whole conversation, all of CLAUDE.md, every file Claude has read, MCP tool names and skill descriptions, plus your new prompt. History grows fastest. Output costs roughly five times as much as input, and thinking tokens count as output.

### Clear and compact

- `/clear` when you switch to unrelated work. A quick test: if your next prompt would make sense in a brand-new session, clear first. Clearing costs nothing.
- `/rename` (or `/clear <name>`) before clearing if you might want the session back; `/resume` returns to it.
- `/compact` with a focus mid-task, for example `/compact keep the API changes and the test commands`. On a long session, compacting is itself a large request.
- Add a `# Compact instructions` section to CLAUDE.md to steer every compaction.
- `/rewind` can drop the last few turns instead. Rewinding keeps earlier turns cached; compacting rewrites everything.
- `/autocompact 200k` (or another value) sets when auto-compaction kicks in on a 1M-token model.
- After compaction, Claude reloads the root CLAUDE.md, unscoped rules, auto memory and the plan. Path-scoped rules come back only when their files are touched. Put key instructions near the top of a SKILL.md, since long skill bodies are truncated from the end.

### Look after the prompt cache

Cached input is much cheaper. These habits keep the cache warm:

- The cache lasts about one hour on a subscription and five minutes on an API key or cloud provider. `ENABLE_PROMPT_CACHING_1H=1` gives API-key users the one-hour cache.
- Run `/compact` before stepping away for longer than that. The first message after a long break misses the cache and pays full price.
- Set model, effort and fast mode at the start of a session. Switching `/model` (opusplan included) or `/effort` mid-conversation re-sends the whole conversation at full price. Turning fast mode off is free.
- Resuming an old session usually pays full price again, because its cache has expired.

### Feed Claude less

- Point to files by path. The help center notes that an `@` mention injects the whole file plus its CLAUDE.md tree, so a bare path ("look at `validateToken` in `src/auth.ts`") is cheaper when Claude needs only part of it. The sessions article adds that `@` saves a Read call when Claude does need the whole file, and that mentioning the same file twice adds a second copy.
- Trim logs and stack traces to the relevant 20 to 30 lines before pasting. Put lockfiles, build logs and data dumps on disk and give Claude the path.
- Use quiet flags on noisy commands, and put them in CLAUDE.md, for example `npx vitest run <file> --reporter=dot`. Command output stays in context for the rest of the session.
- Outputs over 30,000 characters are saved to a file with a preview. `BASH_MAX_OUTPUT_LENGTH` changes that threshold.
- A `PreToolUse` hook can trim test output before Claude sees it, for example keeping only the last 100 lines of `npm test`, `pytest` or `go test`.

### Trim what loads before the first prompt

- Run `/context` in a fresh session to see what is loaded: CLAUDE.md, MCP tool definitions, skill descriptions, memory.
- Turn off MCP servers you don't need with `/mcp`. Prefer CLI tools where they exist (`gh`, `aws`, `gcloud`, `bq`, `psql`); Anthropic says they can be more token efficient.
- Move workflow-specific instructions out of CLAUDE.md into skills. Only a skill's name and description load each session; the body loads when it's used.
- A "codebase overview" skill saves Claude from re-exploring the repo every session.
- Install a code intelligence (LSP) plugin for typed languages, so Claude jumps to definitions instead of searching text.
- In big repos, use `permissions.deny` in `.claude/settings.json` to keep generated files, build artifacts and vendored code out of reach.

### Use subagents for bulky work

- Send log-heavy or search-heavy work to a subagent ("go through this log in a subagent"). It may burn tens of thousands of tokens in its own window and hand back a summary of 1,000 to 2,000.
- Subagents still bill their own requests. Set `model: haiku` (or sonnet) for simple jobs, ask for short summaries, restrict their tools, and check `/usage` for each subagent's share.
- Agent teams use about seven times the tokens when teammates run in plan mode. Keep teams small, use Sonnet for teammates and keep spawn prompts focused.

### Thinking tokens

- Thinking is billed as output, and the default budget can run to tens of thousands of tokens a request. Lower `/effort` on simple work.
- `MAX_THINKING_TOKENS=0 claude` turns thinking off for one session (not on Fable 5). `MAX_THINKING_TOKENS=8000` caps it, on fixed-budget models only.

### Background usage you might not notice

- `/loop` runs a full turn each time inside its session. Run loops from a fresh session in another terminal, not in a long conversation.
- Goal check-ins, prompt suggestions, idle compaction, session recaps, scheduled tasks and cross-session messages all use tokens. `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0` turns off goal check-ins; `/tasks` ends background command check-ins.

### Scripts and automation

- `claude -p ... --bare` starts about ten times faster and skips hooks, skills, MCP servers and CLAUDE.md. Pass only what the run needs with `--system-prompt`, `--mcp-config` and `--settings`. It needs an API key, not the claude.ai login.

### For people building their own agents and tools

From the engineering blog:

- Aim for "the smallest possible set of high-signal tokens." Recall drops as the window fills (context rot).
- Keep lightweight identifiers (paths, queries, links) and load data just in time rather than up front.
- Long-running agents rely on three techniques: compaction, structured notes kept outside the window (a `NOTES.md` or to-do list), and subagents.
- Clearing old tool results is the safest, lightest form of compaction.
- Code execution with MCP: presenting tools as code on a filesystem and filtering data before it reaches the model cut one Google Drive to Salesforce workflow from 150,000 tokens to 2,000 (98.7%).
- Tool design: return high-signal fields instead of UUIDs, offer a `response_format` of concise or detailed (72 tokens against 206 in the Slack example), paginate and truncate by default, and keep tools few and distinct. Claude Code caps a tool response at 25,000 tokens by default.

## One-page cheat sheet

| Situation | Do this |
|---|---|
| Starting a new, unrelated task | `/clear` |
| Long task, context getting full | `/compact keep <what matters>` |
| Last few turns went wrong | `/rewind` |
| Stepping away for over an hour | `/compact` first |
| Changing more than 2 or 3 files | Plan mode (Shift+Tab) |
| Routine or mechanical work | `/model` to Sonnet or Haiku, or `/effort low` |
| Hard bug or architecture | Opus at higher effort, or `max` for this session only |
| Plan big, execute cheap | `/model opusplan` |
| Huge log or wide search | "Do this in a subagent" |
| Where did my quota go? | `/usage`, `/status`, `/context` |
| CLAUDE.md getting long | `/doctor`, move workflows to skills, stay under 200 lines |
| Rule Claude keeps ignoring | Turn it into a hook or deny rule |
| Unused MCP servers | `/mcp` to disable them |
| Claude says it's done | `/verify`, or ask for the command and its output |

## Sources

Claude Code docs
- Best practices for Claude Code: https://code.claude.com/docs/en/best-practices (the older engineering post at anthropic.com/engineering/claude-code-best-practices now redirects here)
- Manage costs effectively: https://code.claude.com/docs/en/costs
- Explore the context window: https://code.claude.com/docs/en/context-window

Claude help center and Academy
- Models, usage, and limits in Claude Code: https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code
- Claude Code power user tips: https://support.claude.com/en/articles/14554000-claude-code-power-user-tips
- Use Claude Code with your Pro, Max, or Ultra plan: https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan
- Choosing the right effort level in Claude Code: https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code

claude.com articles
- Maximizing the value of your Claude Code sessions (Aug 2026): https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions
- The new rules of context engineering for Claude 5 generation models (Jul 2026): https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models
- How Claude Code works in large codebases (May 2026): https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start
- The Claude Code guide for startups (Aug 2026): https://claude.com/resources/articles/claude-code-guide-for-startups

Anthropic engineering blog
- Effective context engineering for AI agents (Sep 2025): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Code execution with MCP (Nov 2025): https://www.anthropic.com/engineering/code-execution-with-mcp
- Writing effective tools for AI agents (Sep 2025): https://www.anthropic.com/engineering/writing-tools-for-agents

Found but not read in full: Best practices for using Claude Opus 4.7 with Claude Code; Equipping agents with Agent Skills; Introducing advanced tool use; Optimizing for cost and intelligence (platform docs); Cost optimization cookbook.
