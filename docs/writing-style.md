# Writing Style

- **Status:** Living document.
- **Last updated:** 2026-12-03

This is the writing standard for Project Vivarium. It applies to documentation, comments, commit messages, and responses. [AGENTS.md](../AGENTS.md) references it. Changes follow the amendment process in AGENTS.md.

## 1. General style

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

## 2. Documentation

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

## 3. Code and comments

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

## 4. Commit messages

Follow Conventional Commits 1.0.0. One logical change per commit.

Format:

```
type(scope): subject

body
```

- **Type:** feat, fix, refactor, perf, docs, test, build, ci, chore, style.
- **Scope:** optional but preferred. The area touched: auth, db, ui, api, deploy, deps, docs.
- **Subject:** imperative mood, lowercase, no trailing period, max 72 characters including the type prefix. Name the thing, the action, or the why.
- **Body:** optional. One blank line after the subject. Wrap at 72 characters. Use it for context the subject cannot carry: what and why, tradeoffs, references.
- **Atomic commits:** one logical change per commit. Split unrelated changes into separate commits.
- **No AI signatures:** no Co-Authored-By, no Generated with, no tool attribution lines.
- **No secrets:** never commit tokens, keys, or credentials.

Examples:

```
feat(auth): add password reset with 30-minute email links
fix(api): stop swallowing validation errors on quote create
docs: add decision log, sweep rule, and design and specs rule
```

Avoid:

```
update
fix bug
wip
Refactored authentication logic.
feat: rewrote everything
Co-Authored-By: ZCode <...>
```

## 5. Responses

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

## 6. Language to avoid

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

## 7. Examples

Avoid: "This function leverages a robust validation mechanism to ensure seamless and efficient data processing."
Prefer: "This function validates the input before processing it."

Avoid: "I have successfully implemented the requested changes to enhance the overall functionality of the application."
Prefer: "Updated the login validation and fixed the error handling."

Avoid: "Initialize the user variable with the retrieved user object."
Prefer: no comment if the code is self-explanatory.

## 8. Core principle

Write only what is necessary. Keep it clear, natural, and useful. The goal is to communicate, not to impress.

If something can be explained in one sentence, do not use three. Prefer simple writing over polished writing, and practical solutions over impressive ones.
