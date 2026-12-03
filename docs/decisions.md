# Decisions

**Status:** Active log. Latest entry on top.
**Timezone:** Asia/Manila (UTC+08:00)

Every add, update, delete, replace, move, or rename of a document is recorded here. One action per entry. Timestamps include the timezone offset.

---

## 2026-12-03T21:02:52+08:00 | Add commit message format to the writing style

**Action:** update
**Documents:** docs/writing-style.md, AGENTS.md, docs/index.md, docs/decisions.md
**What:** Added a commit message section to the writing style: Conventional Commits, atomic commits, subject and body rules, no AI signatures, no secrets. Bumped the contract to 1.3.0.
**Why:** Commit messages are part of the project's writing and were not covered by the standard.
**Evidence:** Discussion on 2026-12-03.
**Sweep:** Checked AGENTS.md, docs/index.md, docs/writing-style.md, and the rest of docs/. Changed the style doc, the contract version and history, and the index description. Left the research documents unchanged.
**Contract:** 1.3.0

---

## 2026-12-03T20:58:28+08:00 | Create docs/decisions.md

**Action:** create
**Documents:** docs/decisions.md
**What:** Added the decision log. Every document action will be recorded here, latest on top, with timestamps and timezone.
**Why:** The contract requires a complete record of document actions.
**Evidence:** Contract v1.2.0, section 9.
**Sweep:** Checked all documents. Created docs/decisions.md. Left the rest to the next entry.
**Contract:** 1.2.0

---

## 2026-12-03T20:58:28+08:00 | Add the sweep rule, the design and specs rule, and the decision log rule

**Action:** update
**Documents:** AGENTS.md, docs/index.md, docs/architecture.md
**What:** Added the mandatory document sweep, the rule that designs and specs must be documented in docs/architecture.md, and the decision log requirement. Marked docs/architecture.md as the canonical design and spec record. Bumped the contract to 1.2.0.
**Why:** New ideas must be checked against every existing document before writing. Design and specs need a canonical home. Document actions need a durable record.
**Evidence:** Discussion on 2026-12-03.
**Sweep:** Checked all documents. Changed AGENTS.md, docs/index.md, docs/architecture.md, docs/decisions.md. Left the rest unchanged.
**Contract:** 1.2.0

---

## 2026-12-03T20:48:39+08:00 | Enforce the writing style on existing files

**Action:** update
**Documents:** docs/arbitration.md, docs/architecture.md, docs/overview.md, docs/related-work.md, docs/action-contract.md, docs/design-rationale.md, docs/embodiment.md, docs/naming.md, docs/memory.md, docs/failure-semantics.md, docs/open-questions.md, docs/principles.md, docs/procedural-layer.md, docs/the-idea.md, docs/trigger-policy.md, docs/references.md
**What:** Removed em dashes and filler words from the existing documents. Left the Weizenbaum citation title unchanged because it is the paper's actual title.
**Why:** The writing standard was added after the documents were written. The documents had to be brought into compliance.
**Evidence:** Contract v1.1.0 and docs/writing-style.md.
**Contract:** 1.1.0

---

## 2026-12-03T20:44:10+08:00 | Split the writing style into docs/writing-style.md

**Action:** update
**Documents:** AGENTS.md, docs/writing-style.md, docs/index.md
**What:** Moved the writing standards out of AGENTS.md into docs/writing-style.md. Added the document workflow to AGENTS.md. Bumped the contract to 1.1.0.
**Why:** Keep the contract focused on binding rules and make the style guide easier to update.
**Evidence:** Discussion on 2026-12-03.
**Contract:** 1.1.0

---

## 2026-12-03T20:39:37+08:00 | Create AGENTS.md and CLAUDE.md

**Action:** create
**Documents:** AGENTS.md, CLAUDE.md
**What:** Moved the binding contract to the repository root as AGENTS.md. Added CLAUDE.md as a pointer to AGENTS.md.
**Why:** The contract belongs at the root where agents and contributors see it first.
**Evidence:** Discussion on 2026-12-03.
**Contract:** 1.0.0

---

## 2026-12-03T20:39:37+08:00 | Delete docs/contract.md

**Action:** delete
**Documents:** docs/contract.md
**What:** Removed the contract from docs/. Its content moved to AGENTS.md.
**Why:** The contract belongs at the root. Keeping two copies would let them drift.
**Evidence:** Discussion on 2026-12-03.
**Contract:** 1.0.0

---

## 2026-12-03T20:31:03+08:00 | Add the binding contract and writing standards

**Action:** create
**Documents:** docs/contract.md, docs/index.md, README.md
**What:** Added the contract with ten non-negotiables, the updatable rules, the amendment process, the documentation rules, and the writing standards as an appendix.
**Why:** The project needed binding rules that outlive conversations.
**Evidence:** Discussion on 2026-12-03.
**Contract:** 1.0.0

---

## 2026-12-03T19:13:08+08:00 | Move the table of contents to docs/index.md

**Action:** create
**Documents:** docs/index.md, README.md
**What:** Added docs/index.md as the canonical table of contents. Slimmed README.md to a project summary that points to the index.
**Why:** The table of contents belongs in the knowledge base, not in the README.
**Evidence:** Discussion on 2026-12-03.
**Contract:** not yet in force

---

## 2026-12-03T18:23:45+08:00 | Seed the research documentation

**Action:** create
**Documents:** README.md, docs/overview.md, docs/the-idea.md, docs/principles.md, docs/architecture.md, docs/action-contract.md, docs/trigger-policy.md, docs/memory.md, docs/procedural-layer.md, docs/arbitration.md, docs/embodiment.md, docs/failure-semantics.md, docs/naming.md, docs/design-rationale.md, docs/related-work.md, docs/evidence.md, docs/open-questions.md, docs/references.md, docs/glossary.md
**What:** Created 17 research documents covering the idea, principles, architecture, design rationale, evidence, and references.
**Why:** The project needed a knowledge base before any implementation.
**Evidence:** Discussion on 2026-12-03.
**Contract:** not yet in force

---

## 2026-12-03T18:18:43+08:00 | Create the repository

**Action:** create
**Documents:** README.md
**What:** Created the private repository eru123/vivarium with an initial README.
**Why:** The project needed a home.
**Evidence:** GitHub repository creation.
**Contract:** not yet in force
