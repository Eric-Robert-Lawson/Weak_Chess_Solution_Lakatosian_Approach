# F Goal: The Off-Host Composition (Why It Exists, the Ledger, and the Core Basis)

**Status.** Written on 14 December 2026, at the designer's direction, from his statements of 10:49, and extended on 17 December 2026, at his direction and with his approval at 08:45, from his statements of 08:37 to 08:45 (statements 13 to 17). It is an open front pending access to test (`boundary_board_states_f_p_survey_operating_loop.md` §3a, item 5). It states the core basis that justifies the off-host composition and what the designer has said about the ledger, the global host, and the difference between progression and play configurations (statement 11). The schematic of the machines and their roles is not specified here. It is the session's compilation, kept close to his words and offered for his correction. Section 1 is his, section 3 is the session's reading, and the rest is pointers and what is open. It adds no primitive, changes no other file and does not touch the hard core. It belongs to the protective belt.

**Scope: the off-host composition only.** The earlier statements on off-host storage, the ledgers and the network of machines are in the operating loop file and are pointed to in section 2, not copied. The form of the survey's output is in `boundary_board_states_f_p_survey_storage_form.md`.

**How to read it.** `[loop n]` is a statement of the operating loop file, and `[goals general n]` and `[survey goal n]` are statements of those files. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program.

---

## 1. The designer's statements (14 December 2026, 10:49; 17 December 2026, 08:37 to 08:45)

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

13. **Cost is read across threads, not per fetch.** (08:37) The cost of generating information is not to be thought of in isolation, as fetching one piece of information for one purpose. It is to be thought of as orchestrating a multi-threaded operation whose threads depend on each other for progression, so that progressing on several threads lets the cost of one generation serve several of them at one cost. He is mapping what the off-host machines can do structurally onto his understanding of the problem space, and lacks first hand experience of the machines and the means to use them (statement 12 and the open front's wait for access).
14. **The route to a state does not change.** (08:37) Take any point of progression, in optimization mode or another. The state reached is an object that is pointed to and never changes. The load bearing construction that has to be repeated to reach it, and so the way to derive it with the survey operation itself, does not change either, and can be kept as a property of the pathing required to reproduce the progress.
15. **The work that could be shared.** (08:37) In the native cadence, with no multi-thread consideration, something is generated and fetched, and stored while there is no off-host storage. Once storage has to be managed it may be deleted. Other fronts progress, and the same or overlapping information has to be generated again. Two such fetches, made for different and discrete reasons, may not have depended on each other to be known to be needed, and could have been made together, the work being done twice. The way to see it is to run the survey operation first, slowly and without this consideration, then read the operation itself to see whether multi-threading reduces work in this way, and keep what is learned forever as a property of the pathing that reproduces the progress most efficiently. There may be a general principle that gives how to multi-thread properly from the structure of the problem space alone, without a first run.
16. **The information that optimizes the cadence is itself a burden, and may not need keeping.** (08:45) The information gained to optimize the cadence can be a storage burden. A principled understanding of the cadence, that gives the time benefit without discovering and saving that information, would be extremely useful. What is kept from the multi-thread logic can be examined to see whether it forms a general principle, or whether it could go into a machine learning model or another approach, as an open front, so that it need not be kept as storage to progress the program. This is like the sentence compression for the choice region: a principled understanding connected to the exit generator and the logic that defines the force region against the choice region. The multi-thread logic may be a precipitant of the ISB definition itself and of the downstream dependents, for whatever goal or task the work is to deliver.
17. **Where this stands.** (08:45) There are many open items to discover. It is a clear understanding in principle that benefits the cost model, and it may not need a burden on storage in the cost model if an invariant or principle is found that optimizes this front cheaply.

---

## 2. Where the earlier statements are

- The off-host answer, the generator not stored, queued generation, what is delegated, what is kept and why, regeneration on demand, the ledger that prepares the next fetch, the network of machines with roles, and the bounded window: [loop 6 to 16].
- The off-host composition as a deliberate specification against the standard approach, and the table of what it moves elsewhere: [loop 29] and §2a.
- The merit, as the designer states it on 13 December: [loop 37].
- Keeping against regenerating as a cost model choice: [generator 45].
- Priors as opportunity costs that can be rederived, and goal segments chained agnostically: [goals general 13, 20]. The choice region description, the bounded search with no memory that generates the same board states again and the flood that generates them once, and the realisation as an open front: [choice region 11, 13]. The route of a certification as what regeneration repeats: [obstruction 25].
- Using priors and progressing them have different costs and tolerances, and are not to be mixed: [goals general 26] and [survey goal 50]. Statement 11 above ties this to the configuration of the machines.

---

## 3. The session's reading (for correction)

1. **What the ledger changes, and what it does not.** The ledger removes the dependence of certification on the priors being held. It does not by itself remove a bound: progress is then limited by the size of the ledger and by the cost of the regeneration chains. A ledger entry is needed only for an ISB that has been certified, so its size follows the frontier reached and, in the optimal mode, the choice region, and not the full landscape. Statement 8 above, and [loop 16], leave open whether the global catalog and the ledger can be hosted cheaply enough. The session records that as open, as he did, and does not read it as showing that no static barrier exists.
2. **The size the statement points at.** At one byte an ISB, the landscape ceiling of about 7.7 × 10^21 ISBs is about 7.7 zettabytes (the session's arithmetic, from the identity file, note 4).
3. **Why the chain metric matters for deleting.** The cost of deleting a prior is the cost of regenerating it, and that accumulates along the route upstream (statement 7). The calculable metric of statement 8 is therefore what would let the keep-or-delete choice be made prior by prior.
4. **The unit of cost is the set of consumers of a generation.** Under statement 13 the keep or delete choice of statement 5 depends on how many threads need a generation and when, and not on one fetch. A generation that several threads need is paid once, if they are scheduled to use it together or if it is kept between them. This is a reading and is not specified as a mechanism.
5. **The route is an object that can be recorded, and it is one composition.** The state reached is fixed by the rules and the recorded choices [goals general 14, 15], and the recorded route to it can be replayed (statement 14). Other routes may reach the same state at a lower score. The ledger of statement 7 is where the route would be kept, and a route that shares work between threads is a composition to be scored against the one that does not.
6. **What the structure gives, and what needs a run.** The structure gives the order of dependency. A survey of an ISB needs only the values of the ISBs its exits reach. ISBs outside each other's downstream are independent. An ISB that several upstream ISBs reach is a shared generation, and that is read from the exits alone. Inside one ISB, board states of one level do not depend on each other and the levels run in order, so the frontier is wide at the first levels and a handful at the last, and the tail has to take its parallelism from other fronts. What the structure does not give is the time and the size of a generation and how long a prior is held, which come from a run. The session reads the schedule as coming from the structure and the costs from a trace. The bounded search with no memory in the choice region file is this in small: it generates the same board states again, where the flood generates them once.
7. **The trace is data, and it is charged.** The information kept to optimize the cadence is added data in the protocol's accounting [protocol §1, item 8], so a way of keeping it is scored like any other description (statement 16). The options the designer names are the trace itself, a principle derived from it, and a learned model. Which scores lower is not known, and none is chosen here.

---

## 4. What is open

1. The schematic of the machines and their roles. It is not specified.
2. The metric of the information requirement chains from ISB to ISB.
3. The size and granularity of the ledger, and whether it can be hosted off the local machine [loop 16].
4. The arrangement of the global host and of a community.
5. The two configurations, progression and play (statement 11), as settings of the machines.
6. The cost terms of delegation: bandwidth, latency, and a physical machine against a server.
7. Testing, which waits on access to the resources [loop 3a, item 5].
8. **The constraints of the multi-thread operation.** They were not made clear and are not specified here: what the ledger must serialise, where a shared generation lives while several threads need it, and what the network costs when one machine holds what another needs (statements 13 and 15, item 6 above).
9. **Whether there is a duplicate or independent work to find.** It is to be seen from the first, slow run of the survey operation, read as statement 15 describes, and no such run has been made for this question.
10. **The form of what is kept to optimize the cadence.** The trace, a principle derived from it, a machine learning model, or another approach, and whether an invariant that gives the schedule cheaply exists (statement 16, item 7 above). It is an open front.
11. **Whether the schedule follows from the ISB definition and its downstream dependents and the goal.** The designer states it may (statement 16). The session's reading in item 6 is a start and is not shown.

---

## 5. Provenance

Written on 14 December 2026 by the session, at the designer's direction, from his statements of 10:49 (1 to 12), and extended on 17 December 2026 from his statements of 08:37 and 08:45 (13 to 17), with his approval of the change at 08:45, and the operating loop, generator, goals general, survey goal and choice region files as cited. Section 3 is the session's reading. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
