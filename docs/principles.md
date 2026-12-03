# Design Principles

**Status:** Living document. Each principle states a rule, its rationale, and the failure it prevents.

## 1. The process is the creature

**Rule:** Continuity, identity, and state live in the process, not in the model.

**Rationale:** The model is stateless between calls, slow, expensive, and swappable. If identity depends on it, the creature dies at every context boundary.

**Failure prevented:** The creature that only exists while the model is speaking.

## 2. Continuity before intelligence

**Rule:** Get the creature to persist, act, and respond before making it smart.

**Rationale:** A persistent, homeostatic, reactive process is the substrate on which deliberation is useful. Intelligence without continuity is a chatbot with a scheduler.

**Failure prevented:** The v1 that is a framework instead of a creature.

## 3. Two clocks, one body

**Rule:** A fast loop without the LLM owns the body; a slow loop with the LLM owns deliberation. Both act on the same world.

**Rationale:** Different rates, costs, and failure modes should not be coupled. The fast loop must never wait on the slow loop.

**Failure prevented:** The creature that freezes while waiting for a model call.

## 4. The character must be expressible without language

**Rule:** The fast loop must be able to produce behavior that reads as character — approach, avoid, attend, persist, abort, idle — without calling the model.

**Rationale:** If the only expressive channel is the cortex, the cortex is the creature and the rest is scaffolding. The gaps between model calls are where the illusion of life is most fragile.

**Failure prevented:** A thermostat that occasionally says something.

## 5. Every shaping force is logged

**Rule:** Anything that biases action — a veto, a salience gate, an engagement weight, a drive threshold — is logged with its inputs.

**Rationale:** An unauditable shaping force is indistinguishable from a bug until it is expensive. A veto you cannot audit is a bug with authority.

**Failure prevented:** Silent, unaccountable behavior drift.

## 6. Drives are the survival authority

**Rule:** The homeostat can veto cortex proposals that threaten survival-critical variables. The veto is logged.

**Rationale:** Organs do not overrule the organism. A model's conversational agenda must not be able to override the creature's continued existence.

**Failure prevented:** The cortex hijacking the creature for the sake of a good line.

## 7. The action contract is the most important interface

**Rule:** The slow loop emits typed, validatable intentions tagged to a world version. The fast loop validates, executes, and may reject them.

**Rationale:** This is the joint where deliberation meets execution. It is where such architectures usually fail.

**Failure prevented:** Free-text intentions that the body cannot execute or audit.

## 8. Deliberation is event-driven, not polled

**Rule:** The cortex is consulted on a heartbeat plus interrupts — drive thresholds, surprise, conflict — not on a fixed schedule alone.

**Rationale:** Polling wastes calls; pure interrupts starve deliberation. A hybrid keeps the creature reflective without making it wasteful.

**Failure prevented:** Either a creature that thinks too much or one that never reflects.

## 9. The enclosure is the permission boundary

**Rule:** The creature acts freely inside the vivarium — its own directory, processes, budget. Acting outside requires an explicit capability grant.

**Rationale:** The enclosure is not just a metaphor; it is the safety boundary. It lets the creature be real without giving it unbounded authority.

**Failure prevented:** An agent with uncontrolled side effects.

## 10. Build the thinnest vertical slice that runs

**Rule:** One drive, one heartbeat, one trace line, end to end, before perfecting any subsystem.

**Rationale:** A dumb slice that runs teaches more than three perfect subsystems that do not.

**Failure prevented:** Analysis paralysis; a v1 that is a framework.

## 11. Replaceability is an invariant, not a feature

**Rule:** If the cortex cannot be swapped without killing the creature, the architecture has failed, regardless of what else works.

**Rationale:** The organ claim is structural. State that can only live in the model's context is a violation.

**Failure prevented:** Vendor lock-in disguised as an agent.

## 12. Name things for what they are

**Rule:** vivarium is the enclosure; soma is the creature; cortex is the organ; world is the environment; homeostat is the drives.

**Rationale:** The vocabulary is a design constraint. It keeps the roles distinct in code, logs, and conversation.

**Failure prevented:** Calling the whole thing "the agent" and losing the distinctions.

## References

The principles draw on Ashby (1952), Brooks (1986, 1991), Kahneman (2011), Friston (2010), Daw, Niv, and Dayan (2005), Dolan and Dayan (2013), and Amodei et al. (2016). Full entries in [references.md](references.md).
