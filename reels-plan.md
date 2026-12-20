# Instagram reels plan: Claude Code tips

Based on [claude-code-optimization-guide.md](claude-code-optimization-guide.md). Each reel is made with Lemo-Opuscar.

## Format for every reel

- 1080×1920 vertical, 15 seconds. Lemo-Opuscar renders vertical when you pass `--size 1080x1920` to its render tools.
- One tip per reel. A viewer should be able to repeat it after a single watch.
- Timing:
  - 0 to 2 s: the hook. A big question or a visible problem, readable with the sound off.
  - 2 to 12 s: the fix. A command or habit shown as an action, not read out as a list.
  - 12 to 15 s: the payoff, then the picture moves back into the opening frame so the reel loops with no visible cut.
- On-screen text: 6 words or fewer per card, set large in the top two thirds. Instagram's buttons cover the bottom and right edges.
- End card: none. The loop goes straight back to the hook, and the caption carries the call to action.
- Series tag in the corner (for example "Claude Code in 15s · #07") so people binge the set.

Loop tricks used below:
- **Match cut:** the last frame is identical to the first.
- **Cycle:** the action ends where it started (a counter resets, a meter refills, an object returns).
- **Pass-through:** the camera pushes into an object and comes out of the same object at the start.

## Series A: Stop wasting tokens (12 reels)

**A1. The backpack.** Hook: "Why is Claude getting slower?" A character walks uphill carrying a backpack, and every old message gets stuffed into it until it bulges. The command `/clear` appears; the pack empties and the character runs. Loop (cycle): new messages start dropping into the empty pack again. Caption: Every message re-sends the whole chat. /clear when you switch tasks.

**A2. The brand-new-session test.** Hook: "Clear or keep going?" A prompt card floats into two doors, "old session" and "new session". It fits the new one perfectly, so `/clear` stamps it. Loop (match cut): the next card floats in. Caption: If your next prompt would make sense in a fresh session, /clear first.

**A3. Compact, don't clear.** Hook: "Mid-task and running out of room?" A long scroll of chat is folded and pressed into a small, neat card labelled "keep: API changes, test commands". Loop (cycle): the card unfolds into a fresh scroll that starts growing again. Caption: /compact keep <what matters>.

**A4. The one-hour ice cube.** Hook: "Going for lunch?" A cache shown as an ice block melts on a clock face as an hour passes. Rewind to the start: `/compact` is pressed before leaving, and the block stays frozen. Loop (match cut): clock hand back at 12. Caption: The cache lasts about an hour on a subscription. Compact before you step away.

**A5. Don't switch horses mid-river.** Hook: "Changing model halfway? Ouch." A rider swaps horses in the middle of a river and the whole cart of conversation has to be carried across again (cost meter spikes). Second take: model chosen on the riverbank, smooth crossing. Loop (cycle): the next rider arrives on the bank. Caption: Set /model and /effort at the start. Switching later re-sends everything at full price.

**A6. Path, not paste.** Hook: "Stop pasting whole files." A 2,000-line file is pasted and fills the screen like a flood. Rewind: a small tag "src/auth.ts → validateToken" is handed over instead, and only one function lights up. Loop (match cut). Caption: Point to the file and the function. Claude reads only what it needs.

**A7. 20 lines, not 2,000.** Hook: "Your stack trace is too long." A huge log unrolls down the screen. A pair of scissors cuts out the 25 lines that matter; the rest falls away. Loop (cycle): the log unrolls again. Caption: Trim logs to the relevant 20 to 30 lines before you paste.

**A8. Turn off the radios.** Hook: "Why is my context full before I type?" A desk with a wall of radios, each an MCP server, all humming. A hand switches off the ones not in use; one stays on and the room goes quiet. Loop (cycle): radios fade back in for the next session. Caption: /context shows what loads. /mcp turns off servers you don't use.

**A9. The diet CLAUDE.md.** Hook: "Your CLAUDE.md is too fat." A scroll with a line counter at 640 lines. Lines that Claude could read from the code fly off; workflows fold into small labelled boxes (skills) on a shelf. The counter lands under 200. Loop (cycle): new notes start creeping back in. Caption: Under 200 lines. Move workflows to skills.

**A10. Send in the scout.** Hook: "A 50,000-line log? Don't read it yourself." A main character waits at camp while a small scout runs into a forest of logs, then comes back with a single note. Loop (pass-through): the camera follows the next scout into the forest. Caption: "Go through this log in a subagent." You get a summary instead of the whole forest in your context.

**A11. Quiet flags.** Hook: "Your tests are shouting." Test output fills the screen in a blur of text. `--reporter=dot` is typed, and it becomes a tidy row of green dots. Loop (cycle): the dots scroll off and the next run starts. Caption: Use quiet flags and put them in CLAUDE.md.

**A12. Rewind, don't compact.** Hook: "Last three turns went wrong?" A filmstrip of turns; the bad frames at the end turn red. `/rewind` snips them off and the earlier frames stay lit (cached). Loop (match cut). Caption: /rewind drops recent turns and keeps the rest cached.

## Series B: Make your plan last (8 reels)

**B1. Truck vs scooter.** Hook: "Using Opus to rename a variable?" A giant truck (Opus) delivers one envelope, and a fuel gauge drops. Next shot: a scooter (Haiku) delivers the same envelope, and the fuel barely moves. Loop (cycle): the next envelope is waiting. Caption: Opus for hard problems, Sonnet for routine work, Haiku for mechanical jobs.

**B2. The architect and the builder.** Hook: "Plan big, build cheap." An architect (Opus) draws a blueprint and hands it to a builder (Sonnet), who builds it. Text: `/model opusplan`. Loop (cycle): the finished house becomes the blueprint for the next job. Caption: opusplan plans with Opus and builds with Sonnet.

**B3. The effort dial.** Hook: "Max effort on everything? Your quota disagrees." A dial turned to MAX: the character overthinks, with thought bubbles piling up. Turned to default: clean work. Turned to low on a tiny task: done in a second. Loop (cycle): dial returns to default. Caption: Start at default. Lower one step for simple tasks.

**B4. Where did my quota go?** Hook: "Usage gone by Tuesday?" A pie chart of usage. `/usage` labels the slices; the biggest one says "long sessions never cleared". A press of `f` shrinks it. Loop (cycle): pie redraws. Caption: /usage shows the breakdown and fixes the big items.

**B5. The shared tank.** Hook: "Chat and Claude Code use the same tank." Two hoses, one labelled Claude and one labelled Claude Code, both drain one fuel tank. Loop (cycle): tank refills at the reset. Caption: Your limits are shared across Claude and Claude Code.

**B6. The hidden API key.** Hook: "Why am I being billed by the API?" A character pays at a toll booth even though they have a pass. A hidden `ANTHROPIC_API_KEY` sticker on the car is peeled off, and the pass works. Loop (match cut): next car arrives. Caption: If ANTHROPIC_API_KEY is set, Claude Code bills that instead of your plan.

**B7. Loops in their own room.** Hook: "Your /loop is eating your session." A loop runs as a spinning wheel inside a crowded room, adding to the pile every turn. It is moved to an empty room next door. Loop (cycle). Caption: Run /loop from a fresh session in another terminal.

**B8. Five hours, one week.** Hook: "Two clocks, not one." A small five-hour clock spins inside a big weekly calendar. Both reset in turn. Loop (cycle). Caption: Pro and Max have a five-hour limit and a weekly limit. /status shows what's left.

## Series C: Better results (10 reels)

**C1. Give it a referee.** Hook: "'Looks done' isn't done." Claude raises a flag saying DONE; a referee (tests) blows a whistle: red. It fixes the bug and the referee waves green. Loop (cycle): next play begins. Caption: Give Claude a test it can run, and ask for the output.

**C2. Plan mode.** Hook: "Changing 10 files? Plan first." A builder starts swinging a hammer, then rewinds and draws a map first. Shift+Tab key glows. Loop (match cut): back to the builder at the start. Caption: Shift+Tab for plan mode. Fix the plan before the code.

**C3. Be specific.** Hook: "'Improve my code' gets you nothing." A blurry target with an arrow missing it. Text sharpens into "Add validation to login() in auth.ts", and the arrow hits the bullseye. Loop (cycle): new arrow. Caption: Name the file, the symptom, and what fixed looks like.

**C4. Be ambitious.** Hook: "Two words that change the result." A small, plain box is built. The words "be ambitious" are typed, and the box grows edge cases, error states and a finished lid. Loop (cycle): it shrinks back to the plain box. Caption: Claude builds the smallest thing that works unless you ask for more.

**C5. Turn rules into hooks.** Hook: "Claude keeps ignoring your rule?" A sticky note says IMPORTANT!!! and keeps falling off the wall. It is replaced by a locked gate (a hook) that won't open until the formatter runs. Loop (cycle). Caption: If emphasis doesn't work, make it a hook.

**C6. The interview.** Hook: "Not sure what you want? Let Claude ask." Claude fires questions; the answers stack into a document labelled SPEC.md. A fresh session picks it up and builds. Loop (pass-through): the camera enters the spec and comes out at the first question. Caption: Have Claude interview you, write SPEC.md, then build in a fresh session.

**C7. Two strikes.** Hook: "When should a note go in CLAUDE.md?" Claude makes the same mistake once (strike one, nothing happens), then again (strike two, the note goes in). Loop (cycle). Caption: Add a CLAUDE.md note the second time you correct the same thing.

**C8. Two failed fixes, start over.** Hook: "Third correction in a row?" A tangled ball of string grows with each correction. Scissors: `/clear`, and one clean string with a better prompt. Loop (cycle): string starts to tangle again. Caption: After two failed corrections, /clear and write one better prompt.

**C9. Parallel worktrees.** Hook: "One Claude is good. Five is better." One desk splits into five desks, each in its own branch, all working at once. Loop (cycle): they merge back to one desk. Caption: claude --worktree for parallel sessions that don't collide.

**C10. Fresh eyes review.** Hook: "Don't let Claude grade its own homework." The same character writes code and gives itself an A+. A second, new character reviews it and circles a bug. Loop (match cut). Caption: /code-review runs a fresh subagent that isn't attached to the code it wrote.

## Series D: Quick hits (6 reels, almost no animation, all type)

Fast, punchy kinetic-type reels for days you want to post cheaply.

- **D1.** "5 commands that save tokens": `/clear`, `/compact`, `/rewind`, `/context`, `/usage`. Each slams in for 2 seconds; the list wipes back to empty.
- **D2.** "Opus, Sonnet, Haiku: which one?" Three cards flip with one job each.
- **D3.** "Every message re-sends the whole chat." One sentence, building word by word, then a counter of tokens ticking up behind it.
- **D4.** "Output costs 5× input." Two stacks of coins, one five times taller.
- **D5.** "98.7% fewer tokens." The 150,000 → 2,000 drop from Anthropic's code-execution-with-MCP post, shown as a number counting down.
- **D6.** "The cheat sheet." The table from the guide, one row every 1.5 seconds.

## Suggested posting order

Start with the reels that have the clearest pain: A1 (backpack), B1 (truck vs scooter), C1 (referee), A4 (ice cube), B3 (effort dial). Then alternate series so the feed doesn't feel repetitive.

## Choosing a style

Series A and B are visual metaphors (backpacks, trucks, ice), so a style with characters and objects suits them: an illustrated, paper-cut, claymation or isometric look. Series C works in the same style, or in a cleaner diagram look. Series D needs a bold kinetic-typography style. Using one style for all of A to C gives the account a consistent look; D can be the exception.
