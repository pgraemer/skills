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
| Action buttons | `#controls` | `controls` on a note, `sendAction` |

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
labels in `pause`, `ask`, `todo` and `pointAt`; the `#controls::before` caption; the
header buttons and their `aria-label`s; the footer texts in the markup, `render` and
`markLive`; and the readouts in `paintPace` (slide, on pace, behind, ahead, wpm). For a
language with other letters than Latin plus German umlauts, widen the letter class in
`unitMs`.

## index.html (deck)

| Piece | Markup and CSS | Script |
| --- | --- | --- |
| Statement slides | `h2.statement`, `.sub`, `.artefact`, `.nums`, `.issues`, `.closing` | none |
| Fake pointer | `#pointer` | `point`, the `point:` branch in `handleAction`, `point('off')` in `go` |
| Actions from the speaker view | none | `handleAction` |
| Brand colours | the `:root` block | none |

The pointer is positioned with `transform: translate(px)`. Don't scale it with `zoom`:
that scales the coordinates too. Change the size of the SVG and the halo instead.

## Actions between the two windows

Speaker view buttons call `sendAction(name)`; the deck's `handleAction(name)` needs a
branch per name. The check script verifies this for `action: '...'` entries. Pointer
actions are sent as `point:<selector>|<index>` and `point:off` and are handled by one
prefix branch.

## Things that went wrong once

- A slide statement in a single-quoted JavaScript string needs a typographic
  apostrophe (`’`), not `'`.
- Without `<meta charset="utf-8">` after the `<title>`, the middle dot and umlauts
  break when the folder is served.
- A stale deck tab makes new features look broken. Reload both tabs after a change.
