# Project Vivarium: Binding Contract

**Version:** 1.0.0
**Status:** Active
**Last updated:** 2026-12-03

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

1. **The organ rule.** The LLM is an organ, not the creature. Continuity lives in the process. If the model becomes the creature, this is a different project.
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
- The writing style specifics in Appendix A.

## 5. Amendment process

1. Propose the change in a new document or a pull request that names the clause.
2. Record the reason: what changed, why, and what evidence or experience supports it.
3. Update the affected documents in `docs/`. Do not leave the old decision in place without a note.
4. Bump the contract version. A non-negotiable change bumps the major version. An updatable rule change bumps the minor version. A clarification bumps the patch version.
5. Record the change in the version history.

A non-negotiable can be replaced, but not silently. The old clause stays in the history with the reason it was replaced.

## 6. Documentation rules

- Filenames are lowercase kebab-case.
- Every document opens with a Status line.
- Every decision records what, why, where, and when.
- Citations are author-year inline, with full entries in `references.md`.
- Speculative claims are labeled as speculative.
- Documents are updated when decisions change. Stale documents are corrected, not left to contradict the record.
- Existing documents are brought into this standard when they are next edited.
- Writing follows Appendix A.

### Decision record template

Use this shape for any decision that changes the design:

```
What: the decision.
Why: the reason and the evidence.
Where: the documents or code it affects.
When: the date and the contract version.
```

## Appendix A: Writing and Communication Standards

### A.1 General style

- Use plain, simple, natural English.
- Be direct and concise.
- Write like a person explaining something to another person.
- Clarity beats impressive writing.
- Use common words.
- Keep sentences and paragraphs short.
- Cut unnecessary explanation, repetition, and filler.
- Do not sound formal, robotic, or promotional.
- Do not use em dashes unless necessary.
- No emojis unless explicitly requested.
- Do not force humor, personality, or enthusiasm.
- Use technical terms only when they help.
- Do not overformat with headings, bold text, or lists.
- Do not sacrifice accuracy for brevity.

### A.2 Documentation

- Write for people who need to understand or use something.
- Focus on what it does, why it matters, and how to use it.
- Use simple, descriptive headings.
- Give practical examples when they help.
- Explain only what needs explaining.
- Avoid long introductions and unnecessary summaries.
- Do not repeat what the code already says.
- Avoid marketing language and exaggerated claims.
- Keep documentation accurate, practical, and easy to maintain.
- Write for the maintainer who arrives in six months. They do not have your context.

### A.3 Code and comments

- Write simple, readable, maintainable code.
- Prefer straightforward solutions over clever ones.
- Use clear names for variables, functions, and classes.
- Follow the project's existing style.
- Avoid unnecessary abstractions and overengineering.
- Comment only when it adds useful context. Explain why, not what.
- Keep comments short and natural.
- No decorative comments or section separators.
- Do not add features or complexity that were not requested.
- Keep error messages clear, specific, and helpful.

### A.4 Responses

- Answer the question directly.
- Start with the answer, not an introduction.
- Give enough to understand the answer, and no more.
- Do not restate the request.
- Avoid unnecessary greetings, compliments, and acknowledgments.
- Do not explain obvious things.
- Use bullet points only when they improve readability.
- Be honest about uncertainty, limitations, and mistakes.
- Do not claim something works or was tested unless it was.
- When completing a task, say what changed and mention important issues.
- Do not end every response with a follow-up question or an offer of help.

### A.5 Language to avoid

Avoid phrases like:

- "Certainly!"
- "Absolutely!"
- "Great question!"
- "Let's dive in."
- "It's important to note that..."
- "In today's fast-paced world..."
- "Furthermore..."
- "Moreover..."
- "In conclusion..."
- "Seamlessly integrate"
- "Robust and scalable solution"
- "Leverage cutting-edge technology"

Use these words only when they have a genuine and specific purpose.

### A.6 Examples

Avoid: "This function leverages a robust validation mechanism to ensure seamless and efficient data processing."
Prefer: "This function validates the input before processing it."

Avoid: "I have successfully implemented the requested changes to enhance the overall functionality of the application."
Prefer: "Updated the login validation and fixed the error handling."

Avoid: "Initialize the user variable with the retrieved user object."
Prefer: no comment if the code is self-explanatory.

### A.7 Core principle

Write only what is necessary. Keep it clear, natural, and useful. The goal is to communicate, not to impress.

If something can be explained in one sentence, do not use three. Prefer simple writing over polished writing, and practical solutions over impressive ones.

## Version history

| Version | Date | Change | Reason |
|---|---|---|---|
| 1.0.0 | 2026-12-03 | Initial contract | First binding version |
