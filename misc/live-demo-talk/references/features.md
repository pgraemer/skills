# Where each piece lives in the templates

Names, not line numbers. Search `assets/prompt.html` and `assets/index.html` for the
name.

## prompt.html (speaker view)

| Piece | Markup and CSS | Script |
| --- | --- | --- |
| Two-column layout | `main` grid, `#script`, `#side` | none |
| Stage directions | `#say .act`, `.ask`, `.todo`, `.now`, `.spoken` | `act`, `pause`, `ask`, `todo` |
| Delivery marks | `#say .fast`, `.slow`, `.w.breath::after` | `fast`, `slow` |
| Pacing | `#pace`, `#slideBar`, `#paceDelta`, `#wpm` | `wrapWords`, `unitMs`, `resetPace`, `paintPace`, `setWpm`, the 200 ms interval |
| Fake pointer chips | `#say .act.point` | `pointAt`, `advancePointer`, the `p` key branch |
| Example links | `#links` | `links` on a note, rendered in `render` |
| Demo buttons | `#controls` | `demoControls`, `sendAction` |
| Agent status and result buttons | `#agent`, `#results` | `pollAgent`, `showResults` |

How the pacing computes time per unit (`unitMs`): a six-letter word takes one beat at
the chosen words per minute; longer words take more, capped; text inside `<strong>` or
`.slow` is slower, `.fast` is faster; a sentence end adds a breath, a comma a short one;
a marker waits its `data-wait` seconds. `budgets` and `startsAt` are parsed from the
`budget` strings with `parseFloat`, so a budget must start with the number of minutes
and must not be 0.

`current` must be set before `render` runs, or the slide bar shows the first slide's
budget after a reload.

### Labels to translate

When the talk is not held in English, translate these in `prompt.html`: the marker
labels in `pause`, `ask`, `todo` and `pointAt`; the `demoControls` labels; the
`#controls::before` caption; the header buttons and their `aria-label`s; the footer
texts in the markup, `render` and `markLive`; `AGENT_STAGES`; `RESULT_LABELS`; and the
readouts in `paintPace` (slide, on pace, behind, ahead, wpm). For a language with other
letters than Latin plus German umlauts, widen the letter class in `unitMs`.

## index.html (deck)

| Piece | Markup and CSS | Script |
| --- | --- | --- |
| Statement slides | `h2.statement`, `.sub`, `.artefact`, `.nums`, `.issues`, `.closing` | none |
| Demo bar | `#demoBar`, `.steps`, `[data-step]` | `setDemo`, `DEMO_STEPS` |
| Job badge | `#demoJob`, `.job-*` SVGs, `jobSwap` and the per-job keyframes | `DEMO_JOBS`, the `data-job` branch in `setDemo` |
| Live reports | `#demoNote` inside the badge | `pollAgent` |
| Tracker on a slide | `.track .step[data-step]` | `setDemo` updates every `[data-step]` |
| Fake pointer | `#pointer` | `point`, the `point:` branch in `handleAction`, `point('off')` in `go` |
| Brand colours | the `:root` block | none |

The pointer is positioned with `transform: translate(px)`. Don't scale it with `zoom`:
that scales the coordinates too. Change the size of the SVG and the halo instead.

The demo bar sits in the top padding of the slides. After changing its height, check
the densest slide with a note of maximum length.

## Lists that must stay in step when the stages change

| File | What |
| --- | --- |
| `server.py` | `STAGES` (name to number), `RESULTS` (result field names) |
| `index.html` | the pills in `#demoBar`, every `[data-step]`, `DEMO_STEPS`, `DEMO_JOBS`, the `.job-*` SVGs and their `data-job` CSS rules, the `demo-*` branches in `handleAction` |
| `prompt.html` | `demoControls`, `AGENT_STAGES`, `RESULT_LABELS` |
| `prompt.md` | the stage names and result fields the agent reports |

## Actions between the two windows

Prompter buttons call `sendAction(name)`; the deck's `handleAction(name)` needs a branch
per name. The check script verifies this for `action: '...'` entries. Pointer actions
are sent as `point:<selector>|<index>` and `point:off` and are handled by one prefix
branch.

## Things that went wrong once

- A slide statement in a single-quoted JavaScript string needs a typographic
  apostrophe (`’`), not `'`.
- Without `<meta charset="utf-8">` after the `<title>`, the middle dot and umlauts
  break when the folder is served.
- A stale deck tab makes new features look broken. The server sends `no-store`; still
  tell the user to reload both tabs after a change.
- An agent that opens its results itself puts a tab over the shared slides. The
  prompt forbids it.
- With flex wrap, the job badge sits beside the pills for a short title and below them
  for a long one. Keep the pills in their own row.
