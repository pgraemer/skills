---
name: live-demo-talk
description: Build a talk as two synced HTML files, a statement-slide deck and a teleprompter-style speaker view with pacing, pauses, questions, actions, a remote fake mouse pointer and example links. Use when the user wants a talk or deck with speaker notes that pace them, stage directions in the notes, a presenter view on a second screen, or a talk held remotely (Teams, Zoom).
---

# Live demo talk

A talk built with this skill is one folder with two files: a deck (`index.html`) for the
shared screen and a speaker view (`prompt.html`) for the speaker's own screen. Opened in
two tabs of the same browser, they stay on the same slide, and the speaker view can move
a pointer on the deck. `assets/` holds working templates, `references/features.md` names
every piece in them, and `scripts/check.sh` verifies the result. Copy from the
templates; don't rewrite them from memory.

## Before you start

Settle these with the user, because each one changes what you build:

- **The thesis.** One sentence the room should believe at the end. A topic or a mood
  is not a thesis; ask until there is one, and what evidence backs it.
- **Language.** Slides and speaker view can differ (English slides, German notes). The
  whole speaker view, including button and marker labels, is in the speaking language.
  The templates are English; translate the labels listed in `references/features.md`.
- **Room or remote.** Remote changes the stage directions: ideas and questions come
  through chat, a show of hands is a reaction, pointing is the fake pointer, nobody
  hears laughter, and every window the audience should see must be on the shared screen.
- **Length.** The total in minutes, which the budgets per slide add up to.

## Set up the folder

Create `<slug>/` and copy `assets/index.html` and `assets/prompt.html` into it. Replace
the placeholders in both files: `TALK_TITLE`, `TALK_KICKER`, `TALK_SLUG` (the folder
name; it names the sync keys, so two talks in one browser never cross-talk) and
`TALK_MINUTES`.

The format, which the check script enforces:

- Neither file has doctype, html, head or body wrappers; both start with `<title>`.
- Scripts are ES5 IIFEs with `var`, no libraries, no build step.
- One `<section class="slide">` per beat in the deck and one entry in the prompter's
  `notes` array per slide, in the same order.
- A slide is a claim written as a sentence, with at most one supporting line or a few
  numbers. Jokes and detail live in the speaker notes.
- Swap the palette in the deck's `:root` block for the brand of the talk.

If the talk already has a deck in another format, port the pieces by name instead of
copying the whole templates.

## 1. Speaker view that paces the speaker

- **Layout:** spoken text on the left, a sticky side column on the right with the cues,
  links and action buttons. Cues are short and quiet; anything the speaker must act on
  goes into the text as a marker.
- **Markers in the text:** `pause(seconds, why)`, `ask(seconds, what to do meanwhile)`,
  `todo(seconds, action)`. Put a question to the audience as spoken text followed by an
  `ask` marker, so the speaker knows exactly when to ask it.
- **Pacing:** while the timer runs, a reading position moves through the text. Word
  length, punctuation (a breath after each sentence), emphasis (`<strong>`), and
  `fast()` / `slow()` passages set the tempo. Mark lists and run-ups as fast, and the
  line that has to land as slow.
- **Budgets:** each note has `budget: '<minutes> min · total <running total>'`. The
  slide bar and the ahead/behind readout come from these, so keep the totals right
  whenever a slide is added or a budget moves.
- **Links:** `links: [{ label, url }]` on a note shows buttons that open examples in the
  browser. Use real examples from the user's repositories or tracker; never invent them.

Write `say` as spoken prose, the way the speaker talks. Marker durations and tempo
factors are guesses until the speaker rehearses. Say so.

## 2. Fake pointer

A `pointAt(seconds, text, targets)` marker is clickable (or the P key). Each click moves
a pointer on the deck to the next target; the click after the last hides it. Targets are
`'<css selector>|<index>'`, looked up inside the current slide, or in the whole page
when the selector starts with `#`. Use it wherever the notes would say "point at".

## 3. Actions on the slides

A note can carry `controls: [{ label, action }]`: buttons in the speaker view that
change something on the deck, such as revealing a hidden line or switching a state. The
deck's `handleAction(name)` needs one branch per action. Use them only where a slide
really changes while it is shown.

## 4. Run it

Serve the folder, so both tabs share one origin:

```sh
cd <slug> && python3 -m http.server 8042
```

Open `http://localhost:8042/index.html` and `http://localhost:8042/prompt.html` in two
tabs of the same browser. Move the deck to the shared screen and keep the speaker view
on your own. The footer of the speaker view says when the two are in sync.

## 5. Verify

- `bash <this skill>/scripts/check.sh <talk folder>` after every pass: slide and note
  counts, matching sync keys, leftover placeholders, unhandled actions, no wrappers.
- `node --check` on both inline scripts.
- Open deck and speaker view through the server and look: no slide overflows at
  1280x720, the pointer lands on its targets, the pacing moves, the sync badge in the
  speaker view's footer goes live.

## Keep the notes current

Keep a `DRAFT.md` in the talk folder with the thesis, the decisions (language, setting,
length), what was counted and when, and what is the speaker's own statement rather than
a measured number. A later session resumes from it.
