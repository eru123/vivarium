# Design Principles

- **Status:** Living document. Each principle states a rule, its rationale, and the failure it prevents.
- **Last updated:** 2026-12-04

## 1. The soma is the creature

**Rule:** Continuity, identity, and state live in the soma, not in any single cortex.

**Rationale:** The soma is the unity of the cortexes. If identity depends on one cortex, the creature dies when that cortex is removed.

**Failure prevented:** The creature that only exists while one organ is speaking.

## 2. Continuity before intelligence

**Rule:** Get the soma to persist, act, and respond before making it smart.

**Rationale:** A persistent, homeostatic, reactive soma is the substrate on which deliberation is useful. Intelligence without continuity is a chatbot with a scheduler.

**Failure prevented:** The v1 that is a framework instead of a creature.

## 3. Two clocks, one body

**Rule:** The homeostat's fast loop owns the body. A cortex's slow loop owns deliberation. Both act on the same shared state and the same world.

**Rationale:** Different rates, costs, and failure modes should not be coupled. The fast loop must never wait on the slow loop.

**Failure prevented:** The creature that freezes while waiting for a model call.

## 4. The character must be expressible without language

**Rule:** The soma must be able to produce behavior that reads as character (approach, avoid, attend, persist, abort, idle) without a chat cortex.

**Rationale:** If the only expressive channel is the chat cortex, the chat cortex is the creature and the rest is scaffolding. The gaps between model calls are where the illusion of life is most fragile.

**Failure prevented:** A thermostat that occasionally says something.

## 5. Every shaping force is logged

**Rule:** Anything that biases action (a veto, a salience gate, an engagement weight, a drive threshold, a repair) is logged with its inputs.

**Rationale:** An unauditable shaping force is indistinguishable from a bug until it is expensive. A veto you cannot audit is a bug with authority.

**Failure prevented:** Silent, unaccountable behavior drift.

## 6. Drives are the survival authority

**Rule:** The homeostat can veto a cortex proposal that threatens survival-critical variables. The veto is logged.

**Rationale:** Organs do not overrule the organism. A cortex's agenda must not be able to override the soma's continued existence.

**Failure prevented:** A cortex hijacking the soma for the sake of a good output.

## 7. The action contract is the most important interface

**Rule:** The cortexes emit typed, validatable intentions tagged to a world version. The soma validates, executes, and may reject them.

**Rationale:** This is the joint where deliberation meets execution. It is where such architectures usually fail.

**Failure prevented:** Free-text intentions that the soma cannot execute or audit.

## 8. Deliberation is event-driven, not polled

**Rule:** A cortex is consulted on a heartbeat plus interrupts (drive thresholds, surprise, conflict), not on a fixed schedule alone.

**Rationale:** Polling wastes calls; pure interrupts starve deliberation. A hybrid keeps the soma reflective without making it wasteful.

**Failure prevented:** Either a creature that thinks too much or one that never reflects.

## 9. The vivarium is the app, not the platform

**Rule:** The vivarium is the container that uses the soma. The world is the platform. The vivarium does not declare the world's capabilities.

**Rationale:** Confusing the two makes the soma depend on a specific app instead of adapting to the world.

**Failure prevented:** A soma that only works in one vivarium.

## 10. The soma discovers the world

**Rule:** The soma probes the world, observes errors, and builds a model of its affordances. It does not wait for a spec.

**Rationale:** The world is too varied to be declared in advance. Discovery is the only way to adapt.

**Failure prevented:** A soma that is blind outside its assumptions.

## 11. The soma repairs itself

**Rule:** When a cortex is incompatible, the soma detects the errors, archives or replaces the cortex, and learns.

**Rationale:** A fixed set of organs cannot survive a changing world. Repair is the condition of persistence.

**Failure prevented:** A soma that dies when one organ fails.

## 12. The soma explores by need and curiosity

**Rule:** Need drives exploration when something fails. Curiosity drives it when nothing is wrong. Both are bounded by a hard safety constraint.

**Rationale:** Pure need is reactive. Pure curiosity is reckless. The dual mode balances repair and discovery.

**Failure prevented:** Either a soma that never discovers or one that destroys itself.

## 13. Build the thinnest vertical slice that runs

**Rule:** One drive, one heartbeat, one trace line, end to end, before perfecting any subsystem.

**Rationale:** A dumb slice that runs teaches more than three perfect subsystems that do not.

**Failure prevented:** Analysis paralysis; a v1 that is a framework.

## 14. Replaceability is an invariant, not a feature

**Rule:** If a cortex cannot be swapped without killing the soma, the architecture has failed, regardless of what else works.

**Rationale:** The organ claim is structural. State that can only live in one cortex is a violation.

**Failure prevented:** Vendor lock-in disguised as an agent.

## 15. Name things for what they are

**Rule:** vivarium is the app; soma is the life; cortex is the organ; world is the platform; homeostat is the self-regulating core.

**Rationale:** The vocabulary is a design constraint. It keeps the roles distinct in code, logs, and conversation.

**Failure prevented:** Calling the whole thing "the agent" and losing the distinctions.

## References

The principles draw on Ashby (1952), Brooks (1986, 1991), Cannon (1932), Friston (2010), Baars (1988), Kephart and Chess (2003), Lungarella, Metta, Pfeifer, and Sandini (2003), Daw, Niv, and Dayan (2005), Dolan and Dayan (2013), and Amodei et al. (2016). Full entries in [references.md](references.md).
