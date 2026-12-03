# Project Vivarium: Binding Contract

- **Version:** 1.8.0
- **Status:** Active
- **Last updated:** 2026-12-03

This file is the binding contract for Project Vivarium. Read it before doing anything in this repository.

## 1. What this contract is

This contract is the set of rules Project Vivarium follows. Some rules are non-negotiable. They define the project. If one changes, the project becomes something else. Other rules are updatable. They can change when evidence or experience shows they should.

The contract binds the project, not any person. Contributing to this project means accepting it.

This is a research project. There is no product, no implementation, and no claim that the architecture works. The contract protects that honesty as much as it protects the design.

## 2. Source of truth

The `docs/` folder is the project's knowledge base. It holds the idea, the principles, the architecture, the decisions, the research, and the evidence.

If a decision is not recorded in `docs/`, it is not part of the project.

Every document records what was decided, why, where it applies, and when. A decision without a recorded reason is a guess, not a decision.

## 3. Non-negotiables

These rules define Project Vivarium. They cannot be traded away for convenience, speed, or features. Changing one requires the amendment process in section 5.

1. **The organ rule.** The LLM is an organ, not the creature. Continuity lives in the soma, the unity of the cortexes. If the model becomes the creature, this is a different project. In the current model, the soma is the unity of the cortexes, and the LLM is one cortex among many. See [docs/ontology.md](docs/ontology.md).
2. **No blocking.** The fast loop never waits on the slow loop. The creature keeps living between model calls.
3. **Explicit action contract.** The slow loop emits typed, validatable intentions tagged to a world version. The fast loop validates them before execution.
4. **Auditable shaping.** Every force that biases action is logged with its inputs. This includes vetoes, salience gates, threshold changes, engagement weights, and routine compilations. An unauditable force is a bug.
5. **Drives are the survival authority.** The homeostat can veto a cortex proposal that threatens survival-critical variables. The veto is logged.
6. **Swappable cortex.** The creature must survive a model swap. State that lives only in the model is a violation.
7. **The enclosure is the permission boundary.** The creature acts freely inside the vivarium. Acting outside requires an explicit grant.
8. **Honest evidence.** Established, speculative, and testable claims are labeled. No fabricated citations, data, or results. No claims of working code that does not exist.
9. **Character without language.** The fast loop can produce behavior that reads as character between model calls.
10. **Docs are the record.** Decisions record what, why, where, and when. A decision not in `docs/` is not part of the project.

## 4. Updatable rules

These rules can change without changing what the project is. Changes follow the normal documentation process: propose, record, update.

- The fast loop rate. 10 Hz is a placeholder.
- The trigger policy details: heartbeat interval, hysteresis, refractory periods, call budget.
- The memory implementation: buffer sizes, decay rates, consolidation schedules.
- The embodiment details: what the creature can touch inside the enclosure.
- The build order and milestones.
- Component names, as long as the roles stay distinct.
- Document structure and formatting.
- The writing style specifics in `docs/writing-style.md`.
- The design and spec location in section 8.
- The decision record format in section 9.

## 5. Amendment process

1. Propose the change in a new document or a pull request that names the clause.
2. Record the reason: what changed, why, and what evidence or experience supports it.
3. Update the affected documents in `docs/`. Do not leave the old decision in place without a note.
4. Bump the contract version. A non-negotiable change bumps the major version. An updatable rule change bumps the minor version. A clarification bumps the patch version.
5. Record the change in the version history and in `docs/decisions/`.

A non-negotiable can be replaced, but not silently. The old clause stays in the history with the reason it was replaced.

## 6. Documentation rules

- Filenames are lowercase kebab-case.
- Every document opens with a Status line.
- Every decision records what, why, where, and when.
- Citations are author-year inline, with full entries in `references.md`.
- Speculative claims are labeled as speculative.
- Documents are updated when decisions change. Stale documents are corrected, not left to contradict the record.
- Existing documents are brought into this standard when they are next edited.
- Significant technical decisions are recorded in `docs/decisions/`. See section 9.
- Writing follows `docs/writing-style.md`.

### Decision record template

Use this shape for any decision that changes the design:

```
What: the decision.
Why: the reason and the evidence.
How: the approach or the constraints for implementing it.
Where: the documents or code it affects.
When: the date and the contract version.
```

"How" is not a full implementation plan. It records the chosen approach and the constraints future work must respect. The ADR template calls this "Implementation notes".

## 7. Adding and writing documents

### The sweep rule

When a new idea, suggestion, or addition arrives, do not write immediately. First traverse every document in `docs/` and check whether the new input requires an update, change, or deletion anywhere.

Record the sweep in the relevant ADR: what you checked, what you changed, and what you left alone. Then write.

This rule exists so the knowledge base stays coherent. A new idea that contradicts an old document is not a new idea until the contradiction is resolved.

### When to add a document

Add a document when the content is stable enough to be referenced later and does not fit an existing document without making that document incoherent. Good reasons:

- A new subsystem or research area needs its own design.
- A decision has lasting consequences and needs a record.
- Other documents will cite it.
- A reference work (style, bibliography, glossary) needs a home.

Do not add a document for a transient note, an unresolved question that belongs in `open-questions.md`, or a topic that fits an existing document. Edit the existing document instead.

### How to add a document

1. Check `docs/index.md` and the existing documents for overlap. If the topic fits an existing document, edit that one.
2. Choose a lowercase kebab-case filename that describes the content.
3. Add the document to `docs/index.md` in the right group, with a status and a one-line description.
4. Open with a Status line.
5. State what the document covers and why it exists.
6. Record decisions with what, why, where, and when.
7. Cite with author-year inline and add full entries to `references.md`.
8. Label speculation as speculation.
9. Link related documents in both directions where it helps.
10. Update any document that should now point to the new one.
11. Record the decision in `docs/decisions/` if it is significant.

### When writing any document

- One document, one purpose.
- Write for the maintainer who arrives in six months.
- Prefer editing an existing document over creating a new one.
- Keep the Status line accurate.
- Correct stale documents instead of leaving contradictions.
- When a document is superseded, mark it as superseded and point to the replacement. Do not delete it silently if other documents link to it.
- Follow `docs/writing-style.md` for the writing itself.

## 8. Design and specs

Designs and specs must be documented. The canonical document is `docs/architecture.md`. It already exists and holds the design, including the technical design. Do not create separate `docs/specs.md` or `docs/design.md` unless a decision log entry says so.

No tech stack or implementation has been chosen yet. When one is, record the decision in `docs/decisions/` and update `docs/architecture.md`.

When a design or spec is replaced, create a new decision record, mark the old record Superseded, remove the old content from the document, and add the new content. The old record stays in `docs/decisions/` with the reason it was replaced.

## 9. Decision records

Significant technical decisions are recorded in `docs/decisions/`. Each decision gets one Markdown file, named `NNNN-descriptive-title.md`. The index in `docs/decisions/README.md` lists ID, title, scope, status, and link, newest first.

Statuses: Proposed, Accepted, Rejected, Deprecated, Superseded.

Rules:

- Check the index before making a significant technical change.
- Read only the records relevant to the current task.
- Follow accepted decisions and their documented constraints.
- If a change conflicts with an accepted decision, report the conflict before proceeding.
- Create a record for significant technical changes. Do not record routine fixes, formatting, minor refactors, or ordinary implementation details.
- Update the record and the index as part of the change.
- Never mark a decision Accepted without explicit approval or documented evidence.
- Never invent historical rationale, alternatives, approvals, or references.
- When replacing a decision, create a new record, mark the old one Superseded, and link them. Do not rewrite history.

Record decisions involving:

- System architecture.
- Module boundaries and responsibilities.
- Technology and dependency choices.
- Database design and data ownership.
- Public APIs and shared contracts.
- Security and authentication.
- Infrastructure and deployment.
- Cross-module conventions.
- Significant performance and scalability trade-offs.
- Exceptions to established architectural rules.

Do not record routine bug fixes, formatting changes, minor refactoring, or ordinary implementation details unless they introduce a lasting technical constraint.

Use the template in `docs/decisions/TEMPLATE.md`.

## Version history

| Version | Date | Change | Reason |
|---|---|---|---|
| 1.8.0 | 2026-12-04 | Add the installer, the model providers, and the wake-up and busy-exemption lifecycle | The project moves from design to distribution; the soma needs an installer, a model configuration, and a crash-safe lifecycle |
| 1.7.0 | 2026-12-04 | Adopt the singleton soma, the ~/.soma-d git-backed data home, the JS SDK and Python soma, and the local socket transport | The project moves from pure theory to a concrete technical design |
| 1.6.0 | 2026-12-04 | Adopt the soma-vivarium-world ontology; add the theory, task model, repair loop, and exploration policy | The ontology expanded; the docs need to reflect the five-part model |
| 1.5.0 | 2026-12-03 | Add How to the decision record template | A decision without an implementation path is incomplete |
| 1.4.0 | 2026-12-03 | Replace the single-file decision log with an ADR system | The project needs searchable, linked decision records that scale |
| 1.3.0 | 2026-12-03 | Add commit message format to the writing style | Commit messages are part of the project's writing standard |
| 1.2.0 | 2026-12-03 | Add the sweep rule, the design and specs rule, and the decision log | New ideas must be checked against all documents; design and specs need a canonical home; document actions need a durable record |
| 1.1.0 | 2026-12-03 | Move writing standards to docs/writing-style.md; add document workflow | Keep the contract focused on binding rules and make the style guide easier to update |
| 1.0.0 | 2026-12-03 | Initial contract | First binding version |
