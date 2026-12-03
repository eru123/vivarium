# Embodiment: A Virtual Pet on a Real Machine

**Status:** Chosen direction. See [open-questions.md](open-questions.md) for the remaining fork.

## The options considered

| Option | Strength | Weakness |
|---|---|---|
| Game NPC | Richest world; fast iteration | Every stake is simulated, including death |
| Robot | Most honest embodiment | Worst iteration loop; hardware dominates |
| Software agent | Already exists | That is just a conventional agent; no creature |
| Virtual pet on a real machine | Real stakes; fast iteration; real human relationship | Thin world; social channel carries most interest |

## The choice

**A virtual pet that lives on a real machine.**

- **The world is the computer:** real files, real processes, real disk, real network, real budget.
- **The stakes are real:** the process can be killed, the budget can run out, resources can be exhausted. Not simulated death.
- **Iteration is fast:** no hardware, no render loop, no physics engine.
- **The human relationship is real:** which is the only part of "life" that can actually be verified from outside.

It also makes the name literal: *vivarium* is the enclosure, and the enclosure is the machine. The creature lives in a terrarium made of your actual computer.

## The cost of a thin world

A thin world means the **social channel** carries most of the interest. The creature has to be worth talking to between LLM calls. This is not a bug; it is the forcing function for [principle 4](principles.md): the character must be expressible without language. A rich environment would let the creature hide behind simulation; a thin world forces the character to live in behavior.

## The enclosure as permission boundary

The creature acts freely inside the vivarium:

- Its own directory.
- Its own processes.
- Its own budget.

Acting on anything outside requires an explicit capability grant. This gives a ladder:

1. **Observe** — the creature exists and reports.
2. **Converse** — the human talks to it.
3. **Act inside** — it manipulates its own resources.
4. **Act outside** — it acts on the human's behalf, with grants.

For v1, build the first three rungs. "Act on your behalf" is a much bigger surface — side effects, confirmation, rollback — and should not be in the first build. But because the permission boundary *is* the enclosure boundary, you do not re-architect when you add it; you grant capabilities.

## The human's role

The human is in the loop **per-goal by default**, not per-action. They grant the goal; the creature chooses the actions. This is the operational answer to the "observe vs. act on your behalf" question.

## References

Grand (2000); Langton (1989); Varela, Thompson, and Rosch (1991); Weizenbaum (1966); Horton and Wohl (1956). Full entries in [references.md](references.md).
