# A1 "The backpack": treatment

Reel 1 of "Claude Code in 15s". Vertical 1080×1920, 30 fps, 15.0 s, seamless loop. English voice, burned-in Swiss captions, `subtitles_en.srt`.

Three layers (from `reels-design-brief.md`): a Swiss Motion Graphics page is the frame; Bit, an original pixel mascot (Mascot Screencast grammar), lives in a redrawn Claude Code terminal; the backpack and the flying context cards are boil-loop props in the bold cut-out look.

## Mascot

The library's copyright rules (DIRECTOR.md §12) don't let a user's film carry Anthropic's Clawd, so the actor is **Bit**: an original 14×13 pixel creature, round body, two big eyes, a single antenna pixel, stubby legs, in periwinkle blue `#5B6CFF` (a hue no UI element uses). Bit stands only on the top edges of real UI elements.

## Three candidate structures

1. **Before / after race.** Split screen: a heavy session on the left, a cleared one on the right, two Bits racing. Clear, but two terminals make each one tiny on a phone, and the split halves the backpack gag.
2. **Countdown to the limit.** A usage meter drains as messages pile up, ending in "limit reached". Strong tension but it's about limits (that's reel B5's job) and the fix arrives too late in 15 s.
3. **One walker, one burden, one cut (chosen).** A single Bit walks along the input box. Every message sent adds the whole history to its backpack, so it swells and Bit slows to a crawl. The cursor types `/clear`; a knife cut deletes the chat; the pack pops empty and Bit runs. A new message drops in and we are back at the first frame. One subject, one goal (keep moving), one turn (`/clear`), and the loop is the story itself: a fresh session starts carrying again.

## Logline and arc

A little pixel helper drags a backpack that swells with every message until one command empties it.

Setup: Bit walks with a light pack (0 to 2 s). Turn: the pack balloons with each send, Bit collapses, `/clear` cuts the history (2 to 10 s). Ending: empty pack, Bit runs, the next task drops in and the loop closes (10 to 15 s).

## Benchmark

- Learn from: Screen Studio product recordings (camera pushes to the caret, smoothed cursor); Experimental Jetset identity animations (one grid, snaps on the beat, huge type next to tiny notes); Duolingo's mascot shorts (anticipation, squash, eyes doing the acting).
- Don't take: any character, logo, layout, melody or shot from them, nor Anthropic's mascot, logo or brand colour.

## Layout (1080×1920, Instagram safe zones respected)

- 6-column grid, 72 px margins, 24 px gutters, 24 px baseline. Grid lines in light grey.
- y 236: notes row, 1 px rule above: "Claude Code in 15s" left, "Series A · Tokens" right.
- y 280 to 560: giant numeral "01" (optically flush left). Right of it, the technical note: "re-sent this turn" and a mono token count that ticks up with each send.
- y 600 to 840: the caption block: a small grey lead-in plus a large bold statement, words clip-revealed on the voice timing.
- y 880 to 1460: the terminal window (dark, rounded, soft shadow) floating on the page. Inside: a Claude Code style session: message rows (`>` prompts and `●` replies) above an input box. A screen-recording camera works inside this window only.
- Nothing readable below y 1500 or in the right 120 px of the lower half (Instagram's caption and buttons).

## Colour

Page `#F2F0EA`, ink `#141414`, greys `#D9D6CE` / `#B8B4AA` / `#7A776F`. Terminal `#17171A`, text `#E8E6E1`, dim `#8A8880`. Signal orange `#FF5A00` means one thing only: **context**. The backpack is orange; a chat row flashes orange when it gets re-sent; the cards flying into the pack are orange. When `/clear` lands, orange vanishes from the frame except the empty pack. Bit is periwinkle.

## Shot list (one continuous take; the camera lives inside the terminal)

| # | Time | Framing | Move | Why |
|---|---|---|---|---|
| 1 | 0.00 to 1.88 | Full terminal | Slow drift at rest | The app is alive; the hook text does the work |
| 2 | 1.88 to 6.56 | Terminal, pushing toward Bit and the pack | Stepped push-in on each send, precise ease, 1.00 → 1.22 | Each message adds weight; the camera leans in with it |
| 3 | 6.56 to 7.03 | Close on Bit, collapsed | Hold | The low point; near silence |
| 4 | 7.03 to 9.38 | Close on the input caret | Push-in to the caret, 1.22 → 1.45 | "This is where it happens": the cursor types `/clear` |
| 5 | 9.38 to 9.84 | Whole terminal | Snap pull-back to 1.00 on Enter | Cause (Enter) and effect (whole chat cut) in one frame |
| 6 | 9.84 to 12.66 | Whole terminal | Held wide, slow drift | Release: Bit hops twice and runs off the right edge, wrapping back in from the left |
| 7 | 12.66 to 15.00 | Full terminal | Settle to exactly the frame at 0.00 | Loop closes |

Signature shot: the knife cut. On Enter, a thin line crosses every chat row top to bottom in order (nearest first) and each row collapses to its midline, while the pack pops empty in the same beat.

## Cue map

128 BPM, beat = 0.46875 s, 32 beats = 15.000 s exactly (8 bars of 4/4). All visual hits on whole frames.

| Beat | Time | Event |
|---|---|---|
| 0 | 0.000 | Loop start. Headline already in place. Kit + bass groove |
| 4 | 1.875 | Send 1 (old history short): rows flash, card flies to pack |
| 6 | 2.813 | Send 2 |
| 8 | 3.750 | Send 3 |
| 10 | 4.688 | Send 4 |
| 11 | 5.156 | Send 5 |
| 12 | 5.625 | Send 6 (the biggest card). Bit slows to a crawl |
| 13.5 | 6.328 | Bit buckles and collapses under the pack: thud |
| 14 | 6.563 | Drums drop. Near silence (room tone, one bass note) |
| 15 | 7.031 | Voice: "Switching tasks?" Camera pushes to the caret |
| 16 to 18 | 7.5 to 8.4 | Cursor types `/clear` on 8th notes |
| 19 | 8.906 | Hard stop: everything silent for half a beat |
| 20 | 9.375 | Enter: knife cut, rows collapse nearest first; drums return with a crash |
| 21 | 9.844 | Pack pops empty, Bit springs up |
| 22 to 27 | 10.3 to 12.7 | Bit hops twice and runs; chiptune lead answers the band |
| 29 | 13.594 | A new message drops into the empty pack (soft paper slap) |
| 30 | 14.063 | Headline wipes back in: "Claude getting slow?" |
| 32 | 15.000 | = beat 0 |

## Voice (Kokoro, American male, calm; numbers spelled out)

| Line | Approx. time | Text |
|---|---|---|
| v1 | 0.15 | Claude getting slow? |
| v2 | 2.06 | Every message carries the whole chat. (Cut from "…with it": the final mix masked the last word.) |
| v3 | 4.6 | Old tasks, old files, all of it. |
| v4 | 7.05 | Switching tasks? Type slash clear. |
| v5 | 10.1 | Same project, empty backpack, full speed. |

## Captions (burned in, Swiss layout, in the caption block)

| Time | Note (small grey, under the statement) | Statement (large bold) |
|---|---|---|
| 14.06 to 2.06 (across the loop) | Tip 01 (note) | Claude getting slow? |
| 2.06 to 7.03 | Old tasks, old files, all of it. (note) | Every message carries the whole chat. |
| 7.03 to 10.5 | Chat history goes. Files stay. (note) | Switching tasks? Type /clear |
| 10.5 to 13.96 | Full speed. (note) | Same project. Empty backpack. |

## Sound design table

| Section | Ambience | Foley | Music |
|---|---|---|---|
| Hook 0 to 1.9 | Faint room tone | Bit's 8-bit steps on twos | Motorik kit (kick, tight snare, closed hat) + picked synth bass, marimba ostinato |
| Load 1.9 to 6.6 | Room tone | Row flash ticks, paper slap per card, cloth strain growing, heavier steps | Same, marimba adds a note per send (build) |
| Collapse 6.3 to 7.0 | Room tone only | Thud + dust | Drums drop; one held bass note |
| Turn 7.0 to 9.4 | Room tone | Keyboard thocks for `/clear`, cursor click | Bass + hat only; hard stop at beat 19 |
| Cut 9.4 to 9.8 | – | Enter clack, ruling-pen "tss" knife cut, row collapse ticks, pop | Crash, full band back |
| Release 9.8 to 12.7 | Room tone | 8-bit jump, landing squash, quick steps | Full band + square-wave chip lead (Bit's voice) |
| Return 12.7 to 15 | Room tone | Soft paper slap (new card), headline wipe snick | Band, last bar leads into the downbeat of the loop |

Two silences: beat 14 (near silence after the collapse) and beat 19 (hard stop before Enter). Sound as transition: the chip lead enters a beat before Bit's first hop (J-cut); the band's last bar runs over the loop point into bar 1 (L-cut, the audio is rendered circular).

## Loop

The picture at 15.0 equals the picture at 0.0 (same rows, pack size, Bit position, caption, camera). Bit's walk cycle and the boil (3 drawings on twos, period 6 frames) both divide 450 frames. Audio is rendered as a circle: tails past 15.0 are added back at 0.0.
