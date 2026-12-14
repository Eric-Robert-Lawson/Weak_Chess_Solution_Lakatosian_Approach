# F Goal: The Off-Host Composition (Why It Exists, the Ledger, and the Core Basis)

**Status.** Written on 14 December 2026, at the designer's direction, from his statements of 10:49. It is an open front pending access to test (`boundary_board_states_f_p_survey_operating_loop.md` §3a, item 5). It states the core basis that justifies the off-host composition and what the designer has said about the ledger, the global host, and the difference between progression and play configurations (statement 11). The schematic of the machines and their roles is not specified here. It is the session's compilation, kept close to his words and offered for his correction. Section 1 is his, section 3 is the session's reading, and the rest is pointers and what is open. It adds no primitive, changes no other file and does not touch the hard core. It belongs to the protective belt.

**Scope: the off-host composition only.** The earlier statements on off-host storage, the ledgers and the network of machines are in the operating loop file and are pointed to in section 2, not copied. The form of the survey's output is in `boundary_board_states_f_p_survey_storage_form.md`.

**How to read it.** `[loop n]` is a statement of the operating loop file, and `[goals general n]` and `[survey goal n]` are statements of those files. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program.

---

## 1. The designer's statements (14 December 2026, 10:49)

1. **Why it exists.** Off-host storage emerged as an integrated specification, an architectural requirement with a deliberate purpose: multi-host delegation that addresses the cost model directly. The reason is the way the storage limitation exists and the way the cost model is measured.

2. **On a single host.** The generator, the survey operation, and the WDL, DTZ and generated exits per ISB, which are priors that can be kept in the total hosted storage or deleted and regenerated, would each have to fit the specification of one machine, with its single-host storage limit inherent.

3. **A composition of machines.** Machines are composed into a schema of networking and delegation between hosts, each with a specific role. The segmentation is chosen to manage the elements of the cost model in a modular design, to maximise reach and resolution. The burden is delegated across machines that together hold what is required to certify as a whole, which sidesteps the single machine's storage limit. Hosts can also be servers, so that no physical machine is needed, but that costs latency and bandwidth, and those costs are part of the composition.

4. **The cost is speed.** The balance is between storage, coverage and speed. The information of the problem space is fixed and cannot be made larger or smaller. A fully resolved static prior for 10^21 ISBs cannot be stored even at one byte an ISB, and that is before the 10^44 positions.

5. **Deleting resolved priors is certain at scale.** Given the survey operation, the storage form, and how they compose with off-host storage and the regeneration built into the method, there will with certainty be a point at scale where some resolved, correct priors have to be deleted to manage the storage of the whole problem space. The consideration is which work took the most effort to resolve, and the cost of deleting it and regenerating it within the storage allowed by the sum of the hosted systems. Regeneration costs storage and also speed. Keeping a prior costs storage explicitly and reduces the time to regenerate.

6. **The question.** How can certification progress if the sum total of hosted storage is always capped below the information of the problem space? Is there always a static barrier to progression?

7. **The ledger.** The off-host design is a tool that integrates regeneration and storage. A ledger manages the building of certification while priors are generated and deleted. Priors can be kept or deleted as one wants, but the ledger that keeps the details of certification can be kept in full and worked on without depending on the priors being constantly generated. Progress can be made on an ISB that can be regenerated, at the cost of regenerating it through the same route taken to certify it. Resolution can be kept or deleted with the cost to regenerate understood precisely, and moving upstream the requirements to rebuild accumulate through the routing it took to certify and build back up compositionally.

8. **A global host.** A global host of resolved ISB information up to the frontier, with the requirements to regenerate accounted for, lets progression be logged and managed globally against the storage needed to host the global catalog. Even with 10^21 ISBs, mapping the landscape this way may need regeneration, or a cheap way to make global hosting possible. A calculable metric of the chains of information requirements from ISB to ISB could inform the difficulty of resolving a given ISB. The ledger and the off-host machine considerations are independent of that metric and can be fitted to a configuration schematic.

9. **The two modes.** The global choice region may be large enough to hold a large portion of the ISBs. It is not known how many ISBs are unreachable once upstream optimality is resolved.

10. **A community.** People can work as a community to progress the program, with a global host for the progression and a specified schematic for the off-host functionality.

11. **Progression and play are different configurations.** Machines can be configured for progression or for play, and the two have different priorities under the cost model. Less speed is tolerated for progression, and speed is maximised during play.

12. **Scope of this statement.** The core basis that justifies the existence of the off-host composition is set out here, to help resolve the full picture, which had been left out.

---

## 2. Where the earlier statements are

- The off-host answer, the generator not stored, queued generation, what is delegated, what is kept and why, regeneration on demand, the ledger that prepares the next fetch, the network of machines with roles, and the bounded window: [loop 6 to 16].
- The off-host composition as a deliberate specification against the standard approach, and the table of what it moves elsewhere: [loop 29] and §2a.
- The merit, as the designer states it on 13 December: [loop 37].
- Keeping against regenerating as a cost model choice: [generator 45].
- Using priors and progressing them have different costs and tolerances, and are not to be mixed: [goals general 26] and [survey goal 50]. Statement 11 above ties this to the configuration of the machines.

---

## 3. The session's reading (for correction)

1. **What the ledger changes, and what it does not.** The ledger removes the dependence of certification on the priors being held. It does not by itself remove a bound: progress is then limited by the size of the ledger and by the cost of the regeneration chains. A ledger entry is needed only for an ISB that has been certified, so its size follows the frontier reached and, in the optimal mode, the choice region, and not the full landscape. Statement 8 above, and [loop 16], leave open whether the global catalog and the ledger can be hosted cheaply enough. The session records that as open, as he did, and does not read it as showing that no static barrier exists.
2. **The size the statement points at.** At one byte an ISB, the landscape ceiling of about 7.7 × 10^21 ISBs is about 7.7 zettabytes (the session's arithmetic, from the identity file, note 4).
3. **Why the chain metric matters for deleting.** The cost of deleting a prior is the cost of regenerating it, and that accumulates along the route upstream (statement 7). The calculable metric of statement 8 is therefore what would let the keep-or-delete choice be made prior by prior.

---

## 4. What is open

1. The schematic of the machines and their roles. It is not specified.
2. The metric of the information requirement chains from ISB to ISB.
3. The size and granularity of the ledger, and whether it can be hosted off the local machine [loop 16].
4. The arrangement of the global host and of a community.
5. The two configurations, progression and play (statement 11), as settings of the machines.
6. The cost terms of delegation: bandwidth, latency, and a physical machine against a server.
7. Testing, which waits on access to the resources [loop 3a, item 5].

---

## 5. Provenance

Written on 14 December 2026 by the session, at the designer's direction, from his statements of 10:49 (1 to 12), and the operating loop, generator, goals general and survey goal files as cited. Section 3 is the session's reading. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
