# Reels design brief

The look and production rules for every reel in [reels-plan.md](reels-plan.md). Decided 20 December 2026.

## The three styles and their jobs

| Layer | Style | Job |
|---|---|---|
| Frame | Swiss Motion Graphics (Lemo-Opuscar) | 12-column grid adapted to 1080×1920, the reel number as a giant numeral, flush-left captions, technical notes in a corner. Snaps on the beat with the precise ease, wipes and knife cuts, no fades. |
| Actor | Mascot Screencast (Lemo-Opuscar) | Clawd, the pixel mascot, lives in a redrawn Claude Code terminal and acts out the tip: hops on UI edges, squash and stretch, eyes do the acting. |
| Props | boil-loop-icons, bold cut-out look (your skill) | The metaphor objects (backpack, ice cube, truck, radios). Chunky flat shapes, thick ink, edges boil on twos. |

How the clash is handled: the Swiss grid never bounces, so the bounce belongs to Clawd only and the wobble to the props only. Each layer keeps its own motion rules, and the contrast between precise frame, pixel actor and hand-made props is the look.

## Look

- Canvas: 1080×1920, 30 fps, 15 s, seamless loop.
- Page: light paper `#F2F0EA`, ink `#141414`, greys for grid lines.
- Terminal: a dark window floating on the page, redrawn in HTML so text stays sharp at any zoom. Commands and UI labels match the real Claude Code.
- Signal colour: orange `#FF5A00`, one per frame, on the hero element (the command being taught, or the prop at the moment it changes).
- Clawd keeps its own colour.
- Props: bold cut-out, ink `#141413`, fills drawn from the same orange plus grey and paper. No second accent colour.
- Type: one neo-grotesque (Inter or Archivo) for the Swiss layer, a mono (JetBrains Mono) inside the terminal.
- Safe area: key text in the top two thirds and away from the right edge, where Instagram puts its buttons.

## Sound

- Generated English voiceover, calm and friendly, about 30 to 35 words per reel.
- A short music bed whose beat the Swiss snaps land on, loop-friendly so the audio doesn't jump at the loop point.
- Light SFX from the mascot style: key clicks, Clawd hops, a pop when a prop changes.

## Text and captions

- English only.
- Subtitles follow Swiss rules: placed on the grid as part of the layout, word by word on the voice timing, not a bar at the bottom.
- No on-screen disclaimer. Each Instagram caption ends with a line such as "Unofficial tips, not affiliated with Anthropic."

## First reel: A1, "The backpack"

Voiceover (29 words):

> Claude getting slow? Every message carries the whole chat with it. Old tasks, old files, all of it. Switching tasks? Type slash clear. Same project, empty backpack, full speed.

| Time | Picture |
|---|---|
| 0.0 to 2.0 s | Swiss hook card: giant "01" numeral, headline "Claude getting slow?" wipes in. Below it, Clawd trudges along the terminal's input box carrying a boil backpack. |
| 2.0 to 6.5 s | Each new message line in the terminal flies into the backpack; it swells and boils harder. Clawd slows, squashes under the weight. Corner note counts tokens up. |
| 6.5 to 10.0 s | The cursor types `/clear` (orange, the one signal element). Knife-cut line through the old chat; the rows collapse to their midlines. |
| 10.0 to 13.0 s | The backpack empties with a pop, Clawd stretches, hops and runs along the input box. Caption "Same project, empty backpack." |
| 13.0 to 15.0 s | A new message drops into the empty backpack. The frame settles into the exact opening layout, so the loop restarts without a cut. |

Caption draft:

> Every message re-sends your whole chat to Claude, old tasks included. Switching to something unrelated? /clear first. Same project, fresh context, fewer tokens.
>
> Unofficial tips, not affiliated with Anthropic.
>
> #claudecode #ai #coding #developer #productivity
