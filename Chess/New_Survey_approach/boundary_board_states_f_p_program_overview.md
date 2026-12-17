# F Goal: The Program Overview (What the Program Is, from the Foundations to the Composed Survey)

**Status.** Replaces the version of this file dated 17 December 2026, 09:37, written on 17 December 2026 at the designer's direction, from his walk-through of the program at 14:54 and the files it points to, including the foundational and F and P architecture files. It is the session's compilation, for his correction. It is the high level reference: what is being built, in the order it is understood, and how the parts connect. Each file named holds the detail, what exists and what is open. It carries no run results and no history, adds no primitive, changes no other file and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. Nothing here is set in stone: a composition that scores better replaces what is written here. What the earlier version held that this one does not is in `boundary_board_states_f_p_program_overview_displaced.md`, pending his decision.

**How to read it.** Square brackets point to where a line comes from, by short name and statement or item number: `method` is `method_read_first.md`; `hard core` is `boundary_board_states.md`, §14; `catalog` is the primitive catalog; `engine` is the engine integration file; `construction` is the F and P construction file; `goals` is the goals general file; `bridge` the Stockfish bridge file; `identity`, `landscape`, `navexits`, `terminal`, `generator`, `loop`, `form`, `region`, `obstruction`, `offhost` are the survey files for boundary identity, boundary landscape, navigation exits, terminal exits, generator, operating loop, storage form, choice region description, exit obstruction and off-host; `protocol` is the storage protocol file; `cost` is the cost model file. Counts are as the files give them. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program.

---

## 1. The method

The program is run by the method in `method_read_first.md`, which is the designer's own and is not Lakatos's [method 1]. A hard core ties the work to the problem space. Integrated specifications are the protective belt: composed to fit the problem space and each other, each in the composition because it does a job under the cost model, or it burdens it [method 5 to 7]. Compositions are stress tested with a cost model built from the hard core, so what a test shows is proof from first principles for what was built [method 9]. Not everything is resolved at the start: a well set core shows the open places [method 10]. The program is to be judged by this method on its own merit (section 9, statement 5). It surveys the landscape of the combinatorial compositions of integrated specifications, to expand the frontier of certainty for the weak solution of chess [goals 33]. The survey operation is one composition. Syzygy is another, and it is not ground truth.

---

## 2. What is being solved: the hard core

**The unit of the solution.** A boundary board state is a drawn position that is an equilibrium, sustained by a cycle of moves of both sides or by a terminal draw reached under optimality, with the losing deviation of each side a recorded property [hard core 7, 8, 10]. It is local when it is checkable from the position alone, and global when it belongs to a family reachable from the initial position under optimal play [hard core 9]. Boundary board states are what separate the choice region, where both sides can stay, from the force region, where one side forces a result [loop 17].

**The weak solution.** It is the forward trace, anchored at the initial position, and the back trace, anchored at the terminal conditions (the mating positions and the equilibria), properly anchored to each other, as in the checkers solution [hard core, status block]. The closure claim is that a route from choice to force cannot pass without hitting a boundary board state. It must be ensured, or the program fails, and it rests on the premise that the initial position is a draw, which is not proven [hard core 11; loop 19].

**The primitives.** The catalog has three, each piece-agnostic: the capture net, whose royal case is the mating net (P-001); chained dependencies (P-003); and the coverage race (P-008) [catalog, status]. A segment of the game fixes the pool of nets that can exist in it, which is where the piece-agnostic catalog becomes a specified segment [catalog, the catalog and the segment]. That is why the program works by segments.

---

## 3. The lowest level: F and P, the programmable goal front, and the engine

**F and P.** F takes goals, engines and priors, and gives a batch of information; P takes that information and converts the old priors into new ones, which go back in as the input of F [construction 1, 4; engine 20]. They are written `F(batches, engine_w, engine_b, priors_w, priors_b, goal_w, goal_b)` and `P(priors_w, priors_b, batch)`, a cumulative, recursive loop that can start from zero priors or from a batch [engine 20; construction 13, 74]. The loop does not depend on a batch being games [construction 96].

**The programmable goal front.** This is where the open options sit. A goal is stored code, a parameter that is the body of the function, and it can be fetched, changed and chained [construction 76]. Its output is carried to the next goal segment, and the chaining does not depend on what any segment specifies [goals 13]. The lowest level fixes no data format for the priors, so that other approaches stay reachable, and Syzygy's result can be emerged by choosing the specifications to match [construction 98; goals 14, 15]. The goals are left unbounded on purpose, as a sandbox [construction 5, 8].

**The engine.** The engine is an evaluator, a black box with the widest compatibility, and the segmentation belongs to the tables [construction 3; engine 6]. The lower level architecture of F and P is embedded in the engine's evaluator, Stockfish being the one the bridge file works on, and the programmable goal front sits in the bridge [bridge 3, 4]. Feeding priors into the evaluator through a bridge is the preferred choice. Without one the same operation happens outside it at an added cost to speed [goals 17, 18]. Exactness is never delegated to the engine [engine, reading 20]. Using priors costs more speed than following a table, and that is the cost of expanding the coverage of certainty [goals 19]. Using priors in play and progressing them have different costs and tolerances [goals 26].

**Where the survey sits.** The survey composition is one chain of goal segments on this front, and Syzygy's is another. Under the survey, the sentence of the choice region file is read as a goal segment [region 9]. The substrate fixes nothing of the composition above it, so the survey is one composition worked from here and not the only one that can be built on it (section 9, statement 9).

---

## 4. Why storage is held off the host

The program holds its storage and its generation across machines, and the reason is the cost model. On a single host the generator, the survey operation and the priors would each have to fit one machine's storage limit [offhost 2]. The information of the problem space is fixed and cannot be made smaller, and a fully resolved prior for every ISB cannot be stored even at one byte an ISB [offhost 4]. So machines are composed into a schema of roles. The burden is delegated across machines that together hold what certification needs, which sidesteps one machine's limit, and the cost is speed [offhost 3, 4]. Each host adds capacity modularly; it does not raise the single-host ceiling [obstruction 21].

A **ledger** keeps the certification, so that resolved priors can be kept or deleted and regenerated through the route taken to certify them [offhost 7]. At scale some correct priors have to be deleted, and what to keep is chosen by the effort to resolve each against the cost of regenerating it [offhost 5]. A **global host** can log progression against the whole catalog [offhost 8]. **Progression and play are different configurations**: less speed is tolerated for progression, and speed is maximized in play [offhost 11]. The machine specification and the schema are not specified in this file; they wait on access to test.

---

## 5. The landscape: irreversible segmented boundaries

**What an ISB is.** An irreversible segmented boundary is the segment of a game between irreversible moves. It is defined by each side's pieces (a bishop by the colour of its square), the pawn placement and the metric conditions: castling rights and en passant [identity 2, 8 and §2]. Every pawn move, every capture and every loss of a castling right is irreversible, so navigation between ISBs runs one way, from the initial position to the endgame ISBs [identity 7, §3]. The fifty-move count and repetition are carried in play and do not define an ISB [identity §6 note 3]. The DTZ is counted to the next zeroing move [loop §2b, note 4]. The move rule is built into construction: where it matters it limits the chaining distance from an exit, and, assuming it is forced, all of this is variable for the programmable front, to be decided during construction (the designer, 17 December, 15:40).

**The 522 events.** The navigation events are the finite set of irreversible changes to an ISB. They were checked exhaustively against the rule set of chess, and that certification carries to their composition [navexits 21, 24]. An ISB is an anchor plus a composition of events [identity 8]. From the definition alone the landscape counts of the order of 10^21 ISBs (the ceiling is 7.7 × 10^21, which includes ISBs chess cannot reach) [identity §6 note 4; landscape §5].

**What is described inside them.** Chess has about 4.8 × 10^44 positions [identity §6 note 7]. They are described within the ISBs, at about 10^23 board states to an ISB on average (6 × 10^22, the session's arithmetic, for correction) [generator §2]. The two fronts split the 44 orders of magnitude at about 21 and 23: the events compress the navigation between ISBs, and the other front works within one ISB [generator 38]. That is a property of the composition.

**Generated, not stored.** The landscape and the exits are generated from definitions. Whether a generated result is kept or generated again is a cost model choice, weighing off-host storage against the cost of regenerating [generator 45]. That is the trade of section 4 applied to generation from first principles, and it is what makes the approach viable at this scale.

---

## 6. The choice region, the force region, and exit obstruction

**Inside an ISB.** The force region is the set of board states from which a side can force a terminal exit, and the choice region is the rest. What the survey does not resolve is a draw, a boundary board state [loop 18; terminal 6].

**Globally.** The program assumes there is no forced win from the initial position, so a global choice region contains it [loop 19; hard core 11]. One may make any move that keeps one inside it. A player who leaves can be forced to lose, an opponent who leaves can be forced to lose, and if both stay the result is a draw [loop 20, 31]. The adversarial nature follows: a side leaves only when the other errs, and each side's priors record its own forced wins while both use both [goals 24; obstruction 5]. A draw region that closes entry to the ISBs beyond it is a local obstruction, disjoint from the global choice region [loop 31].

**Two modes.** In the **exhaustive (general) mode** every exit and every deviation from optimality is covered and stored. In the **optimal mode** both sides play optimally, so exits that upstream certainty shows two optimal players can never reach are removed from the generator, and an ISB whose every exit is shut off is never generated [loop 22, 24; obstruction 6, 7, 9]. This is where the program looks for its saving.

**Exit obstruction.** An exit into an ISB is a hole that the choice regions upstream either close or leave open [obstruction 23]. Whether it is closed depends on the sum of the exits that enter the ISB, not on one exit [obstruction 24]. The more ISBs are resolved, the more is known about which exits are closed [loop 21; obstruction 3, 32]. Its ultimate scope, as the designer states it, is that in optimization mode every downstream ISB is eventually unreachable through the global choice region [obstruction 30]. How far that reaches is for measurement.

The next block is the operation that produces what these regions are made of.

---

## 7. The survey operation

**The exit generator.** For a given ISB, the generator gives every legal move of every board state as one of three: a move that stays inside the ISB, a navigation exit to another ISB, or a terminal exit. It takes the ISB's definition alone, so one logic serves every ISB [generator 12 and §2; loop 3]. Nothing of it is kept on the local machine; what is stored off-machine counts in the sum of off-host storage [obstruction 22].

**Terminal exits.** A terminal exit is a condition terminal for the game that can be reached inside the ISB without an irreversible change. For now it is checkmate alone, by choice. The choice is a cost model one: it keeps the general generator cheap, since the cost of draw logic then falls only on the regions found, and the region found is an underestimate that draw terminal exits can only extend. Where adding draw logic completes the closure of an exit, a downstream dependency is removed. Draw conditions as terminal exits stay open as a composition [terminal 10, 13, 14]. Because unresolved is a draw, dead positions and insufficient material need no enumeration [terminal 6]. The classes of mating nets are swept by the placement of the king to be mated, then by the variance of the other pieces, from the pawnless case by differential [terminal 29 to 43].

**Navigation exits.** The 522 events are fitted to the defined ISB. The larger composition is applied before the smaller, and only joint compatible events compose [navexits 22, 23]. The fitting is a combinatorial problem that the ISB's definition fixes, so the generator needs nothing else [generator 12]. The approach has reached closure as viable in logic. Computing it most efficiently is an open front [generator 27].

**The flood.** The survey works back to front, by retrograde from the exits: the downstream ISBs resolve first, the terminal exits seed the loss levels, and exits into resolved ISBs bring their values. It gives the WDL and the DTZ together, and what is never reached is a draw [loop 4 and §2]. That is sound only if no exit is missed [generator §2].

**The form of what it stores.** The flood gives a sparse form, and the sparse form through a compressor gives the compressed form [form 1]. Syzygy keeps WDL and DTZ decoupled, because they compress better apart [form 13]. The survey chooses, per ISB, between a layered form (the class and the level apart) and a joint form (one array). Which scores lower is itself a calculation the program makes, with the data it adds charged [protocol 1, 8]. The layered form is Syzygy's architecture fed with the survey's arrays: it matches Syzygy's optimal savings first, where its arrays coincide with Syzygy's, and is then optimized upon it, by the survey storing fewer entries and by scoring the index orders, both inside that architecture [protocol §8, items 2, 8; §3 H, item 6]. The joint form is the one that leaves the architecture, and it is smaller where draws are many and larger in other ISBs [protocol §8, item 4]. The best decision over the forms and the orderings, for each ISB, is what the cost model takes. The index order changes the size a good deal, and it was searched only within the generator's family and at up to four pieces, with orders outside the family smaller still for the joint array [protocol §3 H, item 6; obstruction §5, item 13]. The comparison with Syzygy is like for like only on the same random-access architecture [form 16]. Priors are built back to front, from the downstream dependencies, and used front to back in play: a prior holds the board state before each optimal exit, so play crosses from ISB to ISB without loading the downstream [goals 28].

**Calculation A: classifying the choice region against the force region.** The object is fixed by the rules and the exit chain. It can be written as the array, as a sentence (the ISB, a depth, and pointers to the downstream descriptions), or as a bounded search. Each has a size and a time, and the cost model takes the one that scores lower for an ISB [region 1 to 6]. A cheap classification that can be regenerated without the global prior would be a large storage side step [region 13].

**Calculation B: certifying exit obstruction.** B decides from the choice regions whether an exit or a whole ISB is unreachable, and so depends on A [region 5; obstruction 28]. It is a closure over the sum of the exits [obstruction 24].

**What certification removes, and the pruning.** A certified exit, and the board states that depend on it, can be removed from the stored prior and regenerated if needed. Unless every exit of an ISB is shut, the ISB stays and only the states reached through the pruned exits go [obstruction 6, 7]. The removed exit is treated as a draw region in the flood, so the downstream is not navigated to [obstruction 10]. Play on pruned priors needs the opponent's deviation answered, which can need the region regenerated, and that cost falls on play [obstruction 12]. A marker P beside win, draw and loss, or a null entry in its place, records the pruned region, and the choice is scored against the storage the cost model won [obstruction 14 to 17]. Removing an obstructed exit from the compressed form while keeping the storage advantage has no solution; a good one is described in the file [obstruction 33, 34].

**Routing and cadence.** In optimization mode the route to a state does not change, and getting back to a checkpoint is a route that can be optimized [offhost 14]. Running the operation first, slowly, and then reading it shows whether threads that depend on each other can share one generation, and what is kept is a property of the pathing that reproduces progress most cheaply [offhost 13, 15]. Recomposing from the previous point of the optimization mode, against running the chain of goal segments, is measured by the cost model and not assumed [region 9]. What is kept to optimize the cadence is itself a burden, and a principle or a learned model may replace keeping it [offhost 16].

---

## 8. Back to the cost model, with the whole scope

The cost model weighs storage, coverage and time [method 8]. Each specification above is a choice scored by it, per ISB where the choice is per ISB, with the data a description adds charged and the cost of producing kept apart from the cost of using [cost 12; region 6]. The scope it faces is 10^21 ISBs and 10^44 positions against a ceiling on what any set of hosts holds. Where the savings could fall is the optimal mode's certification and the descriptions of A, which shrink what has to be held [loop 26, 28; obstruction 31], and the off-host composition, which spends speed to reach past one machine [offhost 4]. Neither is shown to extend the frontier. The cost of the exit generator information is counted in the sum of off-host storage [obstruction 19 to 22]. Where Syzygy's composition scores lower for an ISB, it is the one to use [cost 10]. Whether a static barrier to progression exists, or the optimal mode moves the frontier, is for measurement [offhost 6; obstruction §3 item 9].

The designer states (16 December, 18:00) that the general principle allows information theory based compression of information to define an object, and generation, to manage storage, and that the reach is limited by an open question of specification management to extend reach, displacing the storage ceiling, and not by any explicit structure.

A better composition may exist and may not be found. That a composition works does not show it is best, and viability is not compatibility: a saving one part allows can conflict with another part's arrangement [method 13]. This overview changes as the program does.

---

## 9. What is stated, what is shown, and what is open (dated 17 December 2026)

**The designer's statements (17 December, 15:10 to 15:51).**

1. **The limits.** I have no access to configure an off-host composition properly, so none has been built. The scope that has been confirmed empirically is the small cases worked on up to this point.
2. **What is not known.** The scale the global choice region needs, and whether it is reachable with the current technology. Practicality depends on the machine specification of the off-host composition and on the feasibility of accumulating the information in storage, on the open fronts that let the information fit the window of allowance for storage, and on the degree to which storage is traded for speed, which may bear on feasibility. The machine specification and the technological paradigm inform and shift the ceiling of reach and the capability to extend the frontier.
3. **Closure of the specification.** The program has reached closure over defining the full landscape required to reach a solution for the problem space of chess, defined entirely, including the concept of a global choice region. It is closure of the problem in terms of specification. It is not a declaration that the problem is solved optimally, or that an empirical solution has been attempted, which my constraints have not allowed. It runs from the ruleset in first principles, with the cost model considered at every point, it is an example of the method in action [method], and it is in a functioning state to show the merit of the approach.
4. **The results.** They already show storage compression savings relative to the Syzygy architecture. The exit generator being generative in the composition, and the off-host composition managing the cost model's concerns, show how this can matter and show savings in the cost model relative to Syzygy, while choosing a different scope from Syzygy's.
5. **How it is to be judged.** (15:12) The claims above are to be judged by the methodology on its own merit, and not from the perspective of the standard methodology, which is hypothesis driven and does not calculate the explicit fitting of the problem space [method 1, 4, 6, 9].
6. **The layered form against Syzygy.** (15:13) When the program is presented the choice of integrated specifications (the form, the ordering and the treatment of free entries), the best decision is equal to or smaller than Syzygy's. The layered form matches Syzygy's optimal savings and is optimized upon it, the ordering was shown to change the end result, and from his understanding it always presents savings.
7. **The cost model without the off-host configured.** (15:40) Without the off-host integrated into a configuration, the cost model on a single machine shares the storage burden. Articulating the point of the program, and demonstrating the principle of what it would do, does not require the off-host to be configured. It is self-evident, because the off-host storage segments the storage burden and can provide whatever storage the machine or server needs for the role delegated to it, whether a physical machine or a server or database online. Latency and bandwidth apply and have to be considered, and that does not bear on the point. The scope of the correction is that the off-host storage is not implemented and its logic is displayed.
8. **Syzygy as the checkpoint.** (15:51) The work Syzygy did is taken as the checkpoint to progress from. It is the integrated specification that Syzygy already did well, and the program extends upon it and does not derive it again. The layered form is checked for improvements in the ordering, and that check was run and showed improvements. If a composition can be improved upon and shown to be better, it replaces what it improves, which is the point of the method [method 6, 7, 8]. Taking it as the checkpoint is a choice of the methodology and is not a limitation of the result.
9. **The substrate is agnostic.** (15:51) The lowest level, F and P with the programmable goal front, allows other approaches agnostically. It lets whatever integrated compositional approach the program's user wants to try be built on it, in any direction and from any basis. The survey composition is the one composition I am working from. That the lowest level fixes nothing of the composition above it is deliberate, and is not a seam [method 6].

**What the files record against each** (the session's reading, for correction).

- **Closure.** The files record closure of the logic of the generator and of both its fronts as viable, and not closure of code [generator 27, 44; terminal 42, 43; loop 37]. Whether the savings extend the frontier is left to the result [loop 37].
- **Confirmed at small scale.** Pawnless ISBs and ISBs with pawns of up to four pieces were surveyed on 16 and 17 December, and the classification equals Syzygy's [region 12, 13]. The stored forms of the priors were compared with Syzygy's files for pawnless ISBs of up to four pieces, with the storage protocol's instrument. Ones with pawns or a castling right are not covered by that comparison [protocol §3 H, item 5]. The figures are in those files.
- **The layered form and the ordering.** The layered form is Syzygy's architecture fed with the survey's arrays, and the survey's free-set difference and the index order are optimizations inside it [protocol §8, items 4, 8]. With the best form and the best order chosen for each ISB, the stored form is equal to Syzygy's files or smaller in every ISB measured, and larger in none [protocol §3 H, item 6]. The layered form at the best order of each array is never larger; at the reference's orders it is larger in a few ISBs by one or two alignment units of 64 bytes. Scoring every order beat the generator's own choice in about half the ISBs measured, and the ordering did not change which form is smaller in any ISB measured [protocol §3 H, item 6]. The joint form is the one that leaves the architecture.
- **What the saving counts.** The comparison is of stored forms. It does not count the exit generator information or the ledger, and the sum of the generator information and the priors is expected to exceed Syzygy's burden [obstruction 19, 20]. Hosting generator information is itself under the ceiling of reality: at one byte an ISB it is of the order of 10^21 bytes [obstruction 22]. The speed of a probe was not measured [protocol §6, item 1]. The cost model saving of the generator and the off-host composition follows from their logic, which is displayed (statement 7); it has not been measured as a total.
- **Built and not built.** The generator from an ISB's conditions has not been built; the placeholder goes through every board state [generator §3]. The off-host composition has not been built [offhost, status line]; its logic is displayed, and the principle does not need it configured (statement 7). Nothing for exit obstruction has been built or certified [obstruction §4].
- **The measure.** The method states that it is a method and not a theory put up for debate, that the problem space is fixed by reality like a lock, that integrated specifications are composed to fit it and each other and are surveyed for how they connect, and that what a test shows is proof from first principles about what was actually built and tested, without a claim that a composition will work [method 1, 4, 6, 9]. The program states the same of itself: no composition is a pass or a failure of the program [goals 33]. Closure of the specification, the cost model calculated at each point and the results at the scope above are therefore the things to judge, and the open items below are what the method leaves open [method 10].
- **Open.** The size of the global choice region and what certifying its border costs [loop 32; obstruction 30, §3 items 6 and 9, §5 item 15], the time of answering from a description [region §5, item 3], and the weighing of time against storage in the cost model [offhost 4; obstruction §5, item 20].

---

## 10. The integrated specifications

| # | Specification | What it fixes | What stays open | Detail |
|---|---|---|---|---|
| 1 | Method, hard core, belt | how a composition is made and tested; boundary board state, closure claim, three primitives | the repertoire | `method_read_first`; hard core §14; catalog |
| 2 | F, P and the programmable goal front | the loop; agnostic chaining of goal segments | what a prior holds; which goals | goals 13 to 15; construction; engine |
| 3 | Engine integration | the engine as evaluator; the bridge puts priors and goals in it | the engine; bridge or no bridge | bridge; goals 16 to 19 |
| 4 | ISB definition and landscape | the unit: pieces, pawn placement, metric conditions; one-way navigation | the representation of an identity | identity; landscape |
| 5 | Navigation exits (522 events) | every irreversible move as a modular event, composed largest first | the most efficient fitting | navexits; navigation event logic |
| 6 | Terminal exits | checkmate classes by king placement and variance | draw conditions as terminal exits | terminal exits |
| 7 | Exit generator | inside, navigation or terminal, from the ISB alone | kept or regenerated, per cost | generator |
| 8 | Survey operation | the back to front flood; WDL and DTZ; two modes | the optimal mode's reach | operating loop |
| 9 | Form of the output | sparse to compressed; layered or joint | the compressor and its order | storage form; protocol |
| 10 | Choice and force region (A) | the object, with several descriptions | which description scores lower | choice region |
| 11 | Exit obstruction and pruning (B) | certification over the sum of exits; removal | certificate form; P or null; no solution for exit granular removal | exit obstruction |
| 12 | Off-host composition | machines with roles; ledger; global host; progression against play | schematic; cadence; the multi-thread constraints | off-host; loop §3a |
| 13 | Cost model | the score of each choice; Syzygy as another composition | the time term; the weighing | cost model; second composition |

---

## 11. How they compose

    hard core (boundary board state, closure claim, primitives)   method
              │
      F, P and the goal front (2) ──── engine, bridge (3)
              │  goal segments chain agnostically; the survey is one chain
              │
      ISB definition and landscape (4)
              ├── navigation exits (5) ─┐
              └── terminal exits (6) ───┴─> exit generator (7)
                                              │
                                  survey operation, back to front (8)
                                              │
                        ┌─────────────────────┼──────────────────────┐
                 form of output (9)   choice / force region (10)     │
                                              │ A                    │
                                   exit obstruction, pruning (11)    │
                                              │ B                    │
                                              └──────> off-host (12) <┘
                                     cost model (13) scores every box

- A feeds B, and B shrinks what A and the form have to hold, which makes the composition recursive.
- The generator is not stored. The survey needs it; off-host (12) holds what is kept.
- Syzygy is the same boxes with other choices: tables by piece combination, no ISB segmentation, one host.
