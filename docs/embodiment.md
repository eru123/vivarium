# Embodiment: The Vivarium as App

- **Status:** Chosen direction.
- **Last updated:** 2026-12-04

## The layering

- **World:** the platform, the environment. It defines what is possible.
- **Vivarium:** the app, the container, the body. It uses the soma.
- **Soma:** the life, the processor, the soul. It contains the cortexes and the homeostat.

The vivarium is not the platform. The world is the platform. The vivarium is the app that runs on the world and uses the soma.

## The options considered

| Option | Strength | Weakness |
|---|---|---|
| Game NPC | Richest world; fast iteration | Every stake is simulated, including death |
| Robot | Most honest embodiment | Worst iteration loop; hardware dominates |
| Software agent | Already exists | That is just a conventional agent; no organism |
| Desktop or server app | Real stakes; fast iteration; real human relationship | Thin world; social channel carries most interest |

## The choice

**The vivarium is a desktop or server app.**

- **The world is the computer:** real files, real processes, real disk, real network, real budget.
- **The stakes are real:** the process can be killed, the budget can run out, resources can be exhausted. Not simulated death.
- **Iteration is fast:** no hardware, no render loop, no physics engine.
- **The human relationship is real:** which is the only part of "life" that can actually be verified from outside.

The robot is an analogy, not the target. The two-wheel robot in [task-model.md](task-model.md) is a way to test the architecture. The real target is a desktop or server app.

## The cost of a thin world

A thin world means the **social channel** carries most of the interest. The soma has to be worth talking to between cortex calls. This is not a bug; it is the forcing function for the character principle: the character must be expressible without language. A rich environment would let the soma hide behind simulation; a thin world forces the character to live in behavior.

## The permission boundary

The soma acts freely inside the vivarium:

- Its own directory.
- Its own processes.
- Its own budget.

Acting outside requires an explicit grant. This gives a ladder:

1. **Sense.** The soma perceives the world through whatever organs it has.
2. **Express.** The soma acts on the world through whatever organs it has.
3. **Act inside the vivarium.** It manipulates its own resources.
4. **Act outside the vivarium.** It acts on the human's behalf, with grants.

The "converse" rung is one case of sense and express, when a chat cortex is present. It is not the default and not the measure of the organism.

## The human's role

The human is the creator and the grantor, not the default chat partner. The human designs the vivarium, grants the soma access, and can teach it skills. The human is in the loop **per-goal by default**, not per-action.

## References

Grand (2000); Langton (1989); Varela, Thompson, and Rosch (1991); Weizenbaum (1966); Horton and Wohl (1956); Gibson (1979). Full entries in [references.md](references.md).
