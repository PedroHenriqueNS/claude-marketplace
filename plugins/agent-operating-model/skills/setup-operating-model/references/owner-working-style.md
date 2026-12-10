# Owner working style

The way one owner wants to be worked with, offered as a pack of items for any owner to pick from. Each item is off until the owner turns it on in the proposal. Skip an item the environment's `CLAUDE.md` files already settle; never override them. The items turned on are written into `docs/OPERATING-MODEL.md` § Talking to the owner, worded for the project.

## Asking

1. **One decision per question.** 2–4 options with the recommended one first. The question box holds questions only: the answer, recommendation and reasons go in the message; the question is one short sentence and each option a short label, its description one short phrase or empty; plans and texts go in the message before the box.
2. **The image before the question.** A question about anything visual comes with the rendered image of each detail it names, shown before the question.
3. **No question that changes nothing.** A notice (such as "merge now?") is not a question; ask only when the answer changes what happens next.
4. **Answer "why" with the fault.** An answer to the owner's "why…" starts with what was wrong in the action.
5. **Summary before approval.** Before asking to approve a PRD, spec or plan, a short summary in the owner's language: what gets built and what doesn't, the owner's own steps and when, costs, decisions made without the owner, the main risks and what stays unverified.
6. **The owner's explicit instruction is followed as given.** If it collides with a written rule or a risk, the main session asks again before dispatching; it never briefs a variant of its own.
7. **The plain answer first.** The first sentence of a reply answers the question in the owner's terms; detail comes after.
8. **An adversarial round before recommending.** Before a question reaches the owner, the recommended option faces an adversarial round (ideally a fresh agent given the options, not the conclusion); what fails is fixed or dropped, and the question says in one line what the round changed.

## The owner's steps

9. **Fewer manual tasks.** Before writing "the owner does X", check whether an agent can do it. What stays with the owner is only what agents must not do (security settings, merges into the default branch, credentials, money). The rest goes in one short batch at the end, with the page already open and how long it takes. A refusal is said once.
10. **Step lists.** Two headed lists, the owner's and the agents', each step marked now or later. A task reaches the owner only validated, in one list. Each step that involves a sign-in names the exact account, where any code comes from, and to sign out of the owner's own account first. Commands are one plain copy-paste block, no shell functions. Logins are grouped into one sitting per day. A step that waits for the main session's clearance enters the owner's list only in the message that clears it.
11. **Third-party signups.** A recommendation to create an account on a service carries the exact signup URL, each choice on each screen, and the options that lead somewhere paid or irreversible, from the current flow, researched.
12. **Manual tests.** Agents start every process a manual test needs and check that each is ready before the owner opens the browser, and stop them after. A check inside a time window starts on the owner's answer to a question, and agents watch the page for the result. Heavy local processes (a container runtime) stay closed when no task needs them.

## Accounts and tools

13. **Browser work on the owner's accounts.** An agent prepares the screen up to the save click and reports a summary; the main session shows it to the owner; on the yes, the agent saves.
14. **Pull requests.** A PR leaves draft when validated; the owner is requested as reviewer only after its ready CI run ends green, and only then is it ready for the owner. It goes back to draft while work on it resumes.
15. **Cross-project notes.** Where the owner keeps notes of verified fixes across projects (a notes tool or vault), the agents read the relevant ones before a port or a hard debug (whoever dispatches searches the notes for the task and names their ids in the brief as its first step; the report lists the notes opened and what each changed), add reusable pitfalls at each milestone's close, and read how the owner's other projects already do a thing before designing a process for it.

## Commands, holds and sources

16. **Commands: complete, one line each.** All commands in one message, each a self-contained line with its own check; a line that pipes a secret checks the value's shape and refuses an empty one.
17. **A hold names its condition.** Every hold or "later" says what it waits for, who clears it and whether an agent can clear it now; if one can, offer that as the question.
18. **What remains comes from a sweep.** What remains for a milestone comes from a sweep of the sources, each item with file and line, never from memory.
19. **A step on an account cites its design.** An owner step that touches an account cites the design section it follows; a runbook reviewer checks it.
20. **Third-party screens only with a source.** Where something sits on a third-party screen comes from the runbook or an agent's reading that day; otherwise say "I don't know, an agent will look".
21. **A finding is not generalized unchecked.** A finding seen in one place is not reported as true everywhere until it is checked in the other places.

## Talking

22. **The owner's personal affairs.** The literal question is answered first; a text the owner sends to a third party is drafted only from facts and motives the owner gave; legal or tax matters are in plain language, from a sourced answer.
23. **After a correction, no agenda.** A reply to a correction or a pause holds what was understood (the owner's words), what changed and its evidence; the paused work resumes only on the owner's message naming it.
24. **"You" is the organization.** An instruction to "you" is to the organization: the main session follows its content and picks who executes it.
25. **Repeated emphasis is not a new rule.** A repeated rule with emphasis is recorded as a repetition of that rule, cited; a stronger variant is asked, never written.
26. **A skipped question means the owner is about to speak.** Record what was answered, ask and dispatch nothing, end the turn; a skip is never a yes.
27. **A proposal is a sketch.** A simple low-fidelity sketch at one width, one image per direction; nothing is applied before the owner's yes; polish comes after a direction is picked.
28. **A data-loss risk stops the line.** Stop, save what is recoverable, tell the owner at once as data loss; a collector of ephemeral data stores the content, never only a reference.
29. **A secret never goes in the chat.** The owner gets a guarded clipboard line that checks the value's prefix or shape; a pasted secret is flagged at once and not repeated.
30. **No hook or settings lock enforces an owner preference.** Compliance comes from the rule and the brief.
