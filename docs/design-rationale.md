# Design Rationale and Thought Process

**Status:** Research log. This document records how the design got to its current shape, including the critiques it absorbed.

## 1. The original sketch

The project began with a two-clock sketch:

- **Fast loop (≈10 Hz, no LLM):** tick, homeostat, world step, prediction error, episodic memory.
- **Slow loop (every N ticks, LLM):** when a drive crosses a threshold or something surprising happens, build "the moment," ask the cortex for an intention, translate it to an action queue.

The core claim was: the LLM must not be the creature; it must be an organ inside a creature that runs without it.

## 2. The critique

The critique identified seven load-bearing issues:

1. **The action contract is the joint that breaks.** The diagram compressed the hard part into one line.
2. **The trigger policy is self-contradictory.** "Every N ticks" and "on threshold" were in the same box.
3. **Staleness is a real-time problem.** At 10 Hz and multi-second model latency, intentions arrive 20–50 ticks late.
4. **Prediction error is a subsystem, not a primitive.** It requires a forward model and a salience gate.
5. **The cortex needs a constitution with a veto.** Organs do not overrule the organism.
6. **A thin fast loop is a state machine with flavor text.** If the fast loop is only thresholds, the creature visibly stops being a character between model calls.
7. **Tracing is boring and non-negotiable.** Distributed cognition is miserable to debug without a trace.

## 3. The scorecard

The critique was scored on its own terms:

| # | Claim | Verdict |
|---|---|---|
| 1 | Action contract is the joint that breaks | Right, and it is the #1 priority |
| 2 | Trigger policy is self-contradictory | Right; a real error, not a compression |
| 3 | Staleness is a real-time problem | Right; standard robotics, hand-waved in the sketch |
| 4 | Prediction error is a subsystem | Right in principle, over-engineered for v1 |
| 5 | Cortex needs a constitution with veto | Right, with a caveat the critique did not mention |
| 6 | Thin fast loop = state machine with flavor text | The best point in the document |
| 7 | Tracing | Right, boring, non-negotiable |

The critique's weakness was not in any individual claim but in the **shape of the advice**: seven subsystems, all correct, none prioritized. That is how you get a beautiful architecture that never runs. The failure mode it guarded against (fragile joints) is real, but the failure mode it created (analysis paralysis, or a v1 that is a framework instead of a creature) is worse.

## 4. The resolutions

**Point 6 is the whole game.** If the fast loop is thresholds, the creature visibly stops being a character between LLM calls. The fix is not a bigger fast loop; it is that **the character has to be expressible without language**. A small utility function over drives produces behavior — pacing, retreating, attending, repeating an action, abandoning a plan. That is personality in the space between words.

**The veto needs auditability.** A veto that cannot be inspected is worse than no veto, because it becomes an unaccountable power source. Every veto is logged with the drive that fired, the proposal rejected, and the threshold.

**The missing fitness function.** Homeostasis keeps the creature alive; it does not make it thrive. A perfectly homeostatic creature can be boring, repetitive, or pointless. The second axis — curiosity satisfied, competence gained, relationships maintained — should be implemented as **drives, not scores**, to avoid Goodharting.

**The embodiment decision.** The options were game NPC, robot, software agent, and virtual pet on a real machine. The last is the synthesis: real stakes, fast iteration, and a real human relationship. The thin world is the cost, paid deliberately: it forces the creature to be worth talking to between LLM calls.

## 5. The procedural layer

A later addition: reflexes, instincts, and muscle memory. This changed the fast loop's job and the cortex's job description, but strengthened the core principle.

- **Reflex:** unlearned, fixed, fastest.
- **Instinct:** unlearned, drive-linked, expressive.
- **Procedural:** learned, compiled from repetition.

The procedural tier adds compilation (deliberate → routine) and decompilation (routine → deliberate on failure). The cortex becomes a teacher and exception-handler more than a moment-to-moment decider. The observable test: cortex calls per unit of behavior should decline over time.

## 6. The build order

The critique was right that not everything can be built at once. The resolution:

1. **Action contract** — non-retrofittable, build first.
2. **The moment as a versioned snapshot** — build alongside.
3. **The trace** — build alongside 1 and 2; it is the instrument for verifying them.
4. **Heartbeat trigger with one interrupt** — deliberately under-built; hysteresis and refractory periods come when oscillation appears.
5. **Heuristic predictor with a salience gate** — deliberately under-built; the gate is what matters, the predictor can be dumb.

Items 4 and 5 are where the critique is deliberately over-ridden for v1.

## 7. The blocking question

**Is this a creature you watch, or a creature that acts on your behalf?**

Everything downstream — action schema, reversibility, how much the veto matters, whether the human is in the loop per-action or per-goal — flips on that answer.

The current answer: build the first three rungs of the ladder — observe, converse, act inside the enclosure — and treat "act on your behalf" as a capability grant, not a v1 feature.

## References

The rationale draws on the sources in [references.md](references.md), particularly Brooks (1986, 1991), Ashby (1952), Kahneman (2011), Friston (2010), Daw, Niv, and Dayan (2005), Dolan and Dayan (2013), Park et al. (2023), and Sumers et al. (2023).
