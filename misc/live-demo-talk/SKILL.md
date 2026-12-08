---
name: live-demo-talk
description: Build a talk as two synced HTML files with a live-demo rig. The rig is a statement-slide deck, a teleprompter-style speaker view (pacing, pauses, questions, actions, a remote fake mouse pointer, example links), a status server with a start script, and an autonomous demo agent that reports its progress onto every slide. Use when the user wants a talk or deck with a live demo that runs while they talk, a prompter that paces them, speaker notes with stage directions, a talk held remotely (Teams, Zoom), or agent status on the slides.
---

# Live demo talk

A talk built with this skill is one folder with a deck (`index.html`), a speaker view
(`prompt.html`), a small status server, and a prompt that an agent runs unattended
while the speaker talks. Everything needed is in this skill: `assets/` holds working
templates, `references/features.md` names every piece in them, and `scripts/check.sh`
verifies the result. Copy from the templates; don't rewrite them from memory.

Every part is optional. Ask which ones the talk needs. A talk without a live demo still
benefits from parts 1 and 2; then delete the demo bar, the trackers and the demo
buttons from the copies.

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
- **What the demo touches.** A demo against a real repository leaves real tickets and
  pull requests. Write down what it may create and what it must never do.
- **How long the demo takes** against how long the talk takes. If the talk can end
  before the agent does, plan a buffer slide before the reveal (part 5).

## Set up the folder

Create `<slug>/` and copy `assets/index.html`, `assets/prompt.html`, `assets/server.py`
and `assets/start-talk.sh` into it. Replace the placeholders in both HTML files:
`TALK_TITLE`, `TALK_KICKER`, `TALK_SLUG` (the folder name; it names the sync keys, so
two talks in one browser never cross-talk) and `TALK_MINUTES`.

The format, which the check script enforces:

- Neither HTML file has doctype, html, head or body wrappers; both start with `<title>`.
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
  links, agent status and the small demo buttons. Cues are short and quiet; anything
  the speaker must act on goes into the text as a marker.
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

Write `say` as spoken prose, the way the speaker talks. Marker durations and tempo
factors are guesses until the speaker rehearses. Say so.

## 2. Fake pointer

A `pointAt(seconds, text, targets)` marker is clickable (or the P key). Each click moves
a pointer on the deck to the next target; the click after the last hides it. Targets are
`'<css selector>|<index>'`, looked up inside the current slide, or in the whole page
when the selector starts with `#`. Use it wherever the notes would say "point at".

## 3. Status server and start script

The server serves the folder with caching off and adds:

- `POST /report`: `stage`, a short `note`, and one field per result link.
- `GET /status`: what deck and prompter poll every second.
- `POST /open`: opens a reported result on the speaker's machine. It calls the macOS
  `open` command; on another system, replace that call.

Rename `STAGES` and `RESULTS` in the server to the stages of this talk's demo, and keep
the deck's and prompter's lists in step with them (`references/features.md` lists
them). `start-talk.sh` is not executable by default; run it with `bash start-talk.sh`.

## 4. Demo state on every slide

The deck's `#demoBar` shows three pills for the stages and a job badge that names the
agent's current job, with one looping icon per job and its latest note. The badge flips
when the job changes. The templates ship the stages ticket, prototype and pull request
as an example: for other stages, rename the pills and `[data-step]` values, the job
titles in `DEMO_JOBS`, and draw one small inline SVG per job. The prompter's small
buttons are the manual override when a report does not arrive.

## 5. The autonomous demo prompt

Start from `assets/demo-prompt.md` and save it as `prompt.md` in the talk folder. The
speaker fills in one line; everything else is decided in advance. What makes it run
without stopping:

- Every question a skill would ask is answered in the prompt.
- It states what the agent may create and what it must not do, as two short lists.
- It gives a time budget per stage and says to cut scope, never stages.
- It reports stage, a note about once a minute, and each result link with `curl`,
  always with a timeout and `|| true`.
- It forbids opening anything on the speaker's screen. The speaker opens results from
  the prompter.

Write the launch command into a "Demo runbook" section of the talk's notes. Running an
agent without permission prompts is only acceptable in a throwaway worktree; say this
to the user and write it into the runbook.

Say on stage what the prompt switched off (interview, preview, review) and which human
gate remains. A demo that hides this undermines the talk.

Add to the talk:

- A **buffer slide** before the reveal with real examples and links in the prompter
  (`links: [{ label, url }]` on a note), so the speaker can fill time until the agent is
  done. Find real examples in the user's repository and tracker; never invent them.
- A **backup ideas** file with a few small ideas that are verified to be missing, in
  case the audience offers none.

## 6. Verify

- `bash <this skill>/scripts/check.sh <talk folder>` after every pass: slide and note
  counts, matching sync keys, leftover placeholders, unhandled actions, no wrappers.
- `node --check` on both inline scripts.
- Open deck and prompter through the server, in two tabs of the same browser, and
  look: no slide overflows at 1280x720 with the demo bar showing a long note, the
  pointer lands on its targets, the pacing moves, the sync badge in the prompter
  footer goes live.
- Reset the server state before the talk: `curl -s localhost:8042/report -d stage=reset`.

The speaker owns the dry run: one full run of the demo prompt with a throwaway idea,
recorded as a fallback, and the cleanup of everything it created.

## Keep the notes current

Keep a `DRAFT.md` in the talk folder with the thesis, the decisions (language, setting,
demo runbook), what was counted and when, and what is the speaker's own statement
rather than a measured number. A later session resumes from it.
