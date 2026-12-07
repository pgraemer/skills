---
description: How I want prose, commits, pull requests and tickets written
---

# Writing

* **Style:** Follow the Google Developer Documentation Style Guide for
  documentation, PR and issue text, and other prose.
* **No em dashes.** Use a comma, colon, parentheses or a new sentence.
* **No AI attribution.** Never mention Claude, Copilot or an AI session in
  commit messages, PRs or issues. Add no `Co-authored-by` trailers and no
  session links or IDs, even if a tool adds them by default.
* **Pull requests:** Keep the description short, and explain what the
  diff can't: how the change is built and why it was made that way. Don't
  restate the code changes file by file.
* **Describe the diff against the base, not the history.** A pull request
  description says what changes compared to the base branch (`main`, or the
  previous pull request in a stack). When you update a description, rewrite
  it from the current diff. Don't describe intermediate states, approaches
  that were tried and dropped, or fixes to code that never reached the base
  branch.
* **Diagrams for complex flows.** When the change involves a flow that is
  hard to follow in prose (several steps, services, states or branches),
  add a small Mermaid diagram to the description: a sequence diagram for
  calls between parts, a flowchart for decisions, a state diagram for
  states. Show only what the change is about, in a handful of nodes. A
  simple change gets no diagram.
* **A pull request in a stack shows the whole.** Start the description with
  one line on the overall goal and which part this is ("Part 2 of 4:
  ..."), then list all parts with this one marked. When there is a
  diagram, every pull request in the stack shows the same diagram of the
  whole flow, with only this pull request's part highlighted: a
  `classDef` for its nodes in a flowchart, a `rect` around its calls in a
  sequence diagram. The rest of the description is about this part.
* **Frontend changes** ideally come with a screenshot of the result in the
  description: the page or the component. A mock is fine. When there is
  no screenshot, don't mention it or explain why.
* **Take the screenshot yourself.** When the `agent-browser` skill is
  available, open the changed page or component with it and take the
  screenshot before you write the description. If you can't attach the
  image to the pull request, give me the file path so I can add it.
* **No routine checks in a pull request.** Leave out test runs and
  validations that belong to the toolchain anyway, such as `npm run lint`
  or `npm run test`. Add a `Testing` section only for testing that went
  beyond that.
* **Acceptance criteria:** Write them from the user's perspective, as
  observable behavior, preferably as Given/When/Then. Never name
  implementation details such as services, payloads or APIs.
* **Reading issues:** When you read a Jira or GitHub issue, fetch its custom
  fields too.
