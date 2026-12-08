IDEA: <replace this with the idea from the audience, one or two sentences>

You are running a live demo in front of an audience, in the DEMO_REPO repository. Nobody
can answer you for the next DEMO_MINUTES minutes. Take the idea above through these
stages, in order, without stopping: STAGE_LIST.

## Rules for the whole run

- Never ask a question and never wait for a confirmation. Wherever a skill tells you to
  ask, interview, confirm or wait for a yes, decide yourself: take the answer you would
  have recommended, and record it as an assumption. This message is my explicit
  confirmation for every write listed under "What you may do".
- If a step fails, do not stop. Retry once, then take the smallest alternative that still
  produces the stage's result, and note it for the summary.
- You have about DEMO_MINUTES minutes in total: BUDGET_PER_STAGE. If a stage runs over,
  cut scope, not stages.
- Read the idea in the smallest sensible way. SCOPE_LIMIT (for example: frontend only;
  no schema change, no migration, no new endpoint, nothing in auth or infrastructure).
- After each stage, print exactly one line: `STAGE DONE: <stage> <url or path>`. Then
  report the result as described under "Reporting to the room". Never open a browser, a
  file or an app on my screen yourself (no `open`, no `gh ... --web`): my screen is
  shared with the audience, and I open the results myself.

## Reporting to the room

The slides behind me show your progress live. Report with `curl` to a local endpoint. A
failed report must never stop or slow you: always use the form below, with the
two-second timeout and `|| true`.

- When you start a stage, send its name and what you are about to do. Stage names are
  STAGE_NAMES. Send `done` after the last stage.

  ```bash
  curl -s -m 2 localhost:8042/report --data-urlencode "stage=STAGE_NAME" --data-urlencode "note=What I am about to do." || true
  ```

- In between, send a note without a stage about once a minute, and whenever you start
  something a spectator would find interesting.

- When a stage is done, send its result so I get a button that opens it. The field is
  named after the result (RESULT_FIELDS) and holds a URL or an absolute path.

  ```bash
  curl -s -m 2 localhost:8042/report --data-urlencode "RESULT_FIELD=<url or path>" --data-urlencode "note=Done." || true
  ```

- A note is one or two short sentences, at most 140 characters, present tense, in plain
  words for people who do not know this product. Say what you are doing and why, not
  which tool you are calling. Never put secrets, tokens or file contents in a note.

## What you may do

- MAY_LIST (for example: create one issue in project X; create one branch, commit to it,
  push it and open one draft pull request; write files inside this checkout only).

## What you must not do

- MUST_NOT_LIST (for example: merge, approve or mark the pull request ready; push to
  `main`; change the ticket after creating it; deploy; run migrations; touch
  infrastructure or CI; create more than one of anything).
- My usual rules about keeping a ticket in step with the work do not apply to this run.

## Stage: STAGE_NAME

Use the SKILL_NAME skill, with these answers given in advance:

- ANSWER_PER_QUESTION (one bullet for every question the skill would ask, including
  "skip the interview" and "skip the preview, create it directly" where that applies).
- Mark what you create as a demo (a label, a title prefix) so it is easy to clean up.

(Repeat the section for each stage.)

## When you are done

Print a summary of at most ten lines: each result with its link or path, the
assumptions you made, and anything that failed.
