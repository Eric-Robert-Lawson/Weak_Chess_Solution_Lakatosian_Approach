# F Goal: The Survey, Empirical Record

> Refactored on 5 December 2026 (session proposal, for the designer's review). Text is unchanged, apart from bracketed pointers of the form [now in the X file] after citations whose target moved. §2, §3.1 and §5 are in the records file, §3 (heading) and §3.2 in the open fronts file, §4 in the history file and §6 in the provenance file. §0 and §1 stay here.


**Status.** A developmental record of constructing the survey, begun on 30 November 2026, as a companion to `boundary_board_states_f_p_survey_goal.md`. It holds the general protocol beside the demonstration's boundary, the designer's statements on constructing it, what the code fixes, what is not in the code, and what is still to be resolved. It takes `boundary_board_states_f_p_construction.md` as its base and changes no other file. It adds no primitive, does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11), and belongs to the protective belt. It is stated in general terms. The statements in §1 are the designer's, kept close to his words and offered for his correction. The readings in §4 are the session's. Stages A and B of the plan for the code were built and run on 2 December 2026, and stage C was built, run and checked and finished on 5 December 2026 (plan file §6). Stage A covers the list of conditions and the spigot function with its inverse, stage B the walk back and the certification check, and stage C the priors and their construction in both modes. A scratch demonstration has been run on the demonstration's boundary, and §0 holds what it showed.

**Scope: the survey is one composition.** (Added 5 December 2026, the session's wording, from goals general statements 14, 15, 33 and 35.) This file concerns the survey, which is one composition of integrated specifications. Where it says 'the approach', 'general', 'agnostic' or 'required', it means within the survey composition, and 'agnostic' of the survey is the designer's word for its applying across boundaries and their metric conditions. The survey's choices (a boundary with its metric conditions M, exits of three classes, priors with a child and d, construction back to front) are requirements of the survey composition alone. Syzygy is another composition, and the lowest level of the program demands none of the survey's choices.

---

## 0. The general protocol beside the demonstration's boundary

The session's compilation of the designer's statements, in a shape he confirmed on 30 November 2026, offered for correction (§1, statement 13). The general case is the method, run on any irreversible segmented boundary. The demonstration's boundary is KRvK, where several steps reduce. Numbers in brackets are statements of the survey goal file unless another file is named.

| Step | Any boundary | KRvK |
|---|---|---|
| 1. The boundary | What irreversible moves have fixed, such as the material, where the pawns stand and the castling rights. It is the first integrated specification and informs the pool of conditions (7, 27, 36; construction file, items 83 and 86) | One piece besides the two kings, no pawns, no castling rights |
| 2. Conditions | Two kinds, numbered: terminal mates and stalemates, and every irreversible move out of the boundary. A capture, a pawn move and the loss of a right are exits of the same kind, and a pawn move needs no mechanism of its own (7, 27, 36; construction file, item 86) | 216 mates and 68 stalemates, counted over every orientation. The one way out is a capture the rules already decide as a draw, so it is redundant and not generated (§1, statement 11) |
| 3. Generation and the spigot function | Composed together, with the nets built in, fitted to the boundary, and folded by the symmetry the boundary allows. The structure of the generation is the addressing. It can be held off the window and fetched part-wise (28, 31, 35, 40 to 42, 45, 47; construction file, items 83, 86 and 95) | One composition of nets, folded by eight symmetries, all held in the window and said to be (§1, statement 10) |
| 4. Back to front | The work goes back from the conditions, not from a list of board states, and every board state the survey can resolve is covered by the end (survey goal file, statement 72). What lies past an exit is already resolved downstream (2, 17, 27, 44; goals general file, statements 7 and 29) | From the mates. Nothing downstream |
| 5. Priors | d (none when truth rooted, statement 73), the child and the distance in plies to it (survey goal file, statements 55 and 56), for either side. The pruned proof tree navigates between priors (statements 60, 62 to 64). The child marks the line of optimal play and gives progression. Priors are added to full coverage first, and the orientation of all of them is then optimized (32, 33, 48, 49; goals general file, statements 19, 20, 24 and 27; §1, statements 17 and 18; cost model file, §1, statements 18 and 19) | The same, with the choice of §1, statement 14. The side with only the king cannot win, so its priors are forced draws with a destination not reached natively |
| 6. Use | What play needs is fetched, and downstream priors need not be in the window. This is a different front from progression (38, 46; goals general file, statement 29) | The same, with nothing downstream to fetch |

**Certification, within step 5** (§1, statement 15). The session's compilation, offered for correction, under the integrated specification of that statement.

| | Any boundary | KRvK |
|---|---|---|
| Where a line of a proof tree ends | A terminal condition, an exit to a board state already certified downstream or one the rules decide, a prior or a recorded certification, or the limit, where it is uncertain | Mate, stalemate, the capture the rules decide, a certified board state, or the limit |
| What is composed | Trees from board states at various depths, overlaid and chained, including across exits | The same, with nothing downstream |

**Scope** (survey goal file, statement 53). The survey is the loop and the orientation calculations for priors and board state understanding, and it generates initial priors for later goals. Part-wise certification, with its chaining of partial certifications, is outside it and stays recorded. The chaining of board state priors is part of it (survey goal file, statement 54). The survey's operation ends at the fixed point of its own loop under its calibration. Later goals can load its priors and progress them with other aims, and a survey can itself be given a prior to start from, to see whether improvements can be made from the state of another prior (survey goal file, statements 58 and 59). Play through the finished priors is navigation between certified priors and makes no choice by an engine, and cost is a measurement between speed, storage and coverage (survey goal file, statements 60 and 61).

**What has been shown so far.** From a scratch demonstration on KRvK, `krvk_child_priors_demo.py`. It is not program code, it uses no engine, and what it shows holds under its own choices.

- Steps 2 and 3: the mates and stalemates were generated and counted, the spigot function and its inverse agreed for every number, and part-wise fetching under a byte limit was simulated with a stand-in for storage outside the window. The size of the generator was not measured, neither what it would put on the machine nor what it would hold off it (survey goal 29 with its note of 7 December 2026).
- Step 4: shown in part. Layers were built outward from the generated mates, but over a list of every board state made at the start. Going back from a condition to the board states behind it was not shown.
- Step 5: shown in part. Every board state with the stronger side to move resolved optimally from the priors, and every child trail ended at its condition, checked separately for windows of one to three moves of that side. As the window widened, fewer priors were needed and each use searched more. The priors took more bytes than the Syzygy tables for this boundary. The d field held the distance to mate, so d as a certification limit was not shown. Priors were removed on coverage alone, so speed and storage did not decide what was kept.
- Step 6: simulated with the demonstration's own search.
- No step has been run with the engine. The survey code of 29 November measures the engine alone (§2).

**What KRvK cannot show.** It never generates an irreversible exit, since its only one is redundant, and it never depends on a downstream boundary. Those parts of steps 2 and 4, and the storage window claim of goals general statement 29, stay untested by it (16).

---

## 1. The designer's statements (30 November and 1 December 2026)

Each statement is an integrated specification and does not exclude other approaches. A sentence beginning "Rests on:" names the statements and files it depends on.

1. **Nothing unspecified is settled by assumption.** Where something is not specified well enough, it is asked about. The session does not make a decision of its own to resolve it in order to deliver something, because the approach has to consider the logic of specifying, and of integrated specification, so that viable approaches are not excluded from the architectural design.
2. **An implementation choice is recorded as a choice.** Implementation choices have to be made. The documents state that each is a choice of integrated specification and can be programmed variably.
3. **The work leads to implementation.** The work builds up to knowing enough to plan code that satisfies what is specified. Code and documents are changed only when the designer approves and confirms.
4. **The conditions are numbered.** The conditions are generated and referenced in numbered form, from the output of the generated solution that provides the pool of these conditions. The work goes back to front from them, to resolve the irreversible segmented boundary and the board states to add to the priors.
5. **The list of conditions, and the two directions of its numbering.** A process generates all the mates and the conditions under which moves leave an irreversible segmented boundary, giving an exhaustive list of these conditions, output as an array or list. The index of an entry in that list is its number. For this ever to be efficient there must be a spigot function and an inverse spigot function. The full list takes a long time to produce on demand and carries storage concerns, and it does not need to be enumerated every time. Sometimes the number is in hand and the board state it stands for is derived. Sometimes the board state is in hand and its number is found. This has been put to him as a viable approach. It has not been created.
6. **What an added board state carries.** A board state added to the priors has the d-depth metric and the child. The child links a downstream board state to another board state prior. The d-depth limit denotes the certification d-depth required to certify the board state, the child, and the condition in the index. The condition is the one that results either in mate or in a change of irreversible segmented boundary. The condition informs the direction of the chaining of the priors, and the child bounds the search space between two priors. Revised on 1 December 2026: the entry holds the child as a reference and the distance in plies to it, in place of the condition (survey goal file, statements 32, 55 and 56).
7. **The engine evaluates between priors.** The engine evaluates between two priors. The board state prior and the child bound the search space, so what is evaluated is the gap between understood and certified priors.
8. **A mate the engine settles on is not enough.** The engine's behaviour of choosing a mate once it resolves one, with no consideration of optimality, is not kept. The search space is bounded by the priors, between two board states. This has to be integrated into the approach, since leaving the engine's behaviour in produces bad results.
9. **Where the uncertainty is.** The uncertainty lies in the generation and spigot logic; in the logic of keeping, adding or omitting board states from the priors, which concerns not only the pool in each round but the priors as a whole, balanced for speed, storage and coverage; and in the explicit logic of how the engine is handled with priors, both Syzygy and the ones being constructed. The rest he takes to be documented appropriately. The integrated specification of the numbered conditions is his to resolve, in the way he has in mind.
10. **The KRvK example keeps its stored outputs in the storage window, and says so.** The designer states that in working out the KRvK example, for documentation, what holds the outputs outside the window can be kept an integrated specification: the generated outputs are stored, with all of it in the burden of the storage window, so that the principle of what is being done and how it works is articulated while it is clearly denoted that this is being done. It is a choice of integrated specification for the example (statement 2), where the storage outside the window is deliberately variable (survey goal file, statement 47).
11. **In the KRvK example, a condition the rules already decide is redundant.** (30 November 2026) The designer states, of the boundary taken for the demonstration, that its only irreversible event short of a terminal condition leads to a draw the rules already decide. That condition is redundant and is not generated: the evaluator sees it natively, and it can arise only after a sub-optimal move. This holds within the integrated specification of the survey approach and the choice of the d-depth metric and the child (survey goal file, statement 32), and does not exclude other approaches.
12. **The demonstration goes ahead even where Syzygy comes out ahead.** (30 November 2026) The designer states that KRvK is to be demonstrated even if the cost model shows the result to be inferior to the Syzygy solution (survey goal file, statement 20; `boundary_board_states_cost_model.md` §1, item 10). This holds within the integrated specification of the survey approach and the choice of the d-depth metric and the child (survey goal file, statement 32), and does not exclude other approaches.
13. **An example is specified with its general case.** (30 November 2026) The designer states that KRvK is specified in detail while the general case is documented beside it: the nuances of the terminal conditions and of irreversible segmented boundaries, which reduce in complexity when applied to KRvK, are carried forward in the documents so that the approach can be generalized. The general case is reflected in the method, with generation and the spigot function, and in the work used to progress. As long as the example progresses with the general case in view, the work does not have to be rederived for the program to progress.
14. **For the KRvK example, coverage and a time allowance are held, and storage is minimized.** (30 November 2026. The session's proposal, which the designer agreed to.) A prior is judged by trying it with and without it, relative to the other priors, with the engine at time t. Full coverage and a time allowance for each board state in use are held. A prior is removed while both still hold, trying first those that save the most for the least added search, and this is repeated until nothing changes, since removing one changes what the others are worth. It is a choice of integrated specification for the example (statement 2). The value of the allowance is not set.
15. **Certification by proof trees.** (30 November 2026) The designer states that there is a protocol for understanding when to do proof tree checks for certification, that its behaviour is to follow as he states it and not approximately, and that this is for certification.
    - Where the engine chooses a sub-optimal move, and the optimal move from that board state can be resolved from a proof tree exhaustively covered within the d-depth limit, giving closure and certainty of optimality, that gives the proof tree for all its deviations too.
    - The proof tree covers radially from the d-depth limit, and may or may not cover existing priors.
    - Where it certifies optimality within the limit, it can still certify even where some branches are stated to remain uncertain. Any optimality that requires certification outside the d-depth limit is expected. This is what the d-depth limit denotes.
    - By expanding the d-depth limit, finding the proven optimal route within it and chaining together, there is an understanding of coverage from the composition of those proof trees overlaid.
    - He puts it that perhaps a composition of board states at various depths gives a partial certification that another partial certification can be combined with to provide full certification. A batch of board states with various d-depth limits together reveals optimal coverage that provides further certification when considered part-wise in composition.
    - That certification can be depended on, and even recorded as certifications that can be proven by regenerating them.

    Rests on: the d-depth metric and the child, configured this way (survey goal file, statements 32, 48 and 49), with d as the certification depth checked to determine the optimal move (§4, reading 2). The proof tree statements of the goal front were in the exact check goal file, now retired and ported to survey goal §5 (§4, reading 6).

    Combining partial certifications is part-wise certification. It is outside the scope of the survey goal and is kept here as progress (survey goal file, statement 53).
16. **Priors are decided by their orientation under a time cost.** (30 November 2026) The designer states that priors can be placed in a smart way to reduce the burden of having to regenerate the entire proof tree to reach the child prior, which can be used to segment the work, and that this is why there is a benefit to adding priors neither at the immediate neighbour of a board state nor at the extreme end of the proof tree. The cost required to resolve the search space of a board state relative to its child is a time cost of the evaluation of each board state, so there is an explicit cost in speed to be understood in the balance, because it is a matter of fitting constraints. What is costly to rederive depends on where the priors are placed and on the cost of bounding the search between priors, so it is about the orientation of the board state priors for the optimality of the cost model. This is what entirely informs decisions about priors in reality.

    Rests on: the d-depth metric and the child (survey goal file, statement 32).
17. **The child gives progression.** (30 November 2026) The designer states that the child metric informs the next prior, and that the next child reached, sharing the same condition, is progression. This was given in answer to how a search tells that a prior it reaches moves it forward. Revised on 1 December 2026: the entry no longer holds a condition (statement 24), so progression is the next child reached.

    Rests on: the d-depth metric and the child (survey goal file, statements 17, 32 and 48).
18. **Priors are for both sides.** (30 November 2026) The designer states that priors are both Black and White priors, that there is no reason they should be only White, and that the generalized understanding integrates priors being able to be added for both sides (goals general file, statements 24 and 27).

    Rests on: priors for each side as goals general statement 24 gives them.

19. **A better line past the limit is accepted.** (30 November 2026) The designer states that any recorded prior must resolve an optimal route to mate. It need not resolve all lines, and a more optimal route may be found later because not all branches are resolved. An optimal route can be resolved within a d-depth limit with some branches left unresolved because the window is reached. That is a partial depth certification and not a complete one, which is why the d-depth limit is carried forward in the prior. A more optimal line past the limit is expected and is the accepted threshold of certifying the board state as a prior in the first place. The limit exists because of storage window limitations. The chaining of priors informs reachability, resolving certainty beyond reach that is pre-certified as optimal within the storage window's limit. This is a deliberate architectural choice, part of full coverage with limited depth as against exhaustive coverage.

    Rests on: the d-depth metric and the child, with d as the certification depth (survey goal file, statements 32, 44 and 49; §4, reading 2).

20. **The condition is the anchor of the optimal route.** (30 November 2026) The designer states that the conditions allow an entire optimal line to be connected when priors are chained, and that the terminal condition informs the direction of the search toward optimality when chaining. The child metric bounds the search space between priors. The condition, when the chained priors are followed, helps inform how to focus the search for the mate or condition, and how one knows one is closer and not farther. It is a meta-informative piece of a prior, the anchor point of the optimal routing from back to front, and a surface for integrated specifications to query if anything more is built on it. Otherwise it may be only a storage burden that can be removed to reduce what each entry stores. He raises that as a possibility. Superseded on 1 December 2026 by statement 24: the condition is not held, and the distance in plies to the child takes its place.

    Rests on: a condition and a child held in the prior (survey goal file, statements 17 and 32), as they stood before statement 24.

21. **What is done with stored search results depends on the goal.** (30 November 2026) The designer states that what is done with stored search results depends on the integrated specification that is best for the goal. It is left until it is understood which conditions matter for when to clear and when not to, and resolving it needs detailed specification. Taken further on 1 December 2026 for typical use and for progression (survey goal file, statement 50).

    Rests on: the goal that is chosen.

22. **The first search between priors.** (1 December 2026) The designer confirms that full coverage in the search between priors means switching off the engine's shortcuts that skip or reduce replies. A set depth starting at 4 is fine, and it is always a variable knob that can be calibrated.

    Rests on: survey goal file, statement 51.

23. **The child is a reference, not a board state.** (1 December 2026) The designer states that the child metric should not in itself be the board state, since a board state is costly in storage. A child that is referenced exists as a board state prior and so has an index, such as a row, which the metric can reference. A child from the generated set is denoted differently, to show where it comes from.

    Rests on: survey goal file, statements 32 and 55.

24. **The condition becomes the distance in plies to the child.** (1 December 2026) The designer states that the condition can be replaced by the distance, in plies, between the board state prior and its child, since the chaining of priors can resolve navigation of optimality and the condition no longer serves a purpose in the prior. The distance scopes the proof size requirement between the two and guides rederivation. The condition idea shifts to this understanding. The board states the work goes back from can still be generated, and serve as children, in the generated set where they are not priors. This changes the storage requirement of each entry.

    Rests on: survey goal file, statements 32 and 56.

25. **The d-depth limit and the distance to the child are different things, and the distance is within the certified depth.** (1 December 2026, revised later that day) The designer states that the two are not to be blended. The d-depth limit bounds what can be certified as optimal and reachable. It states that the child is the optimal choice when the proof tree at the d-depth limit size is considered. The distance to the child is another proof tree, created during play to arrive at optimal navigation between priors. It is the depth required to resolve the board states properly and find the route to the child, the precise number of plies required, no more and no less, and the composition of the moves that make it up is not known from the number. The orientation of the priors bounds the search space, and the depth required, to resolve the gap between them. This is a critical part of the integrated specification choice. Revision: earlier on 1 December 2026 this read that the distance is not bounded by the d-depth limit. The designer states that this was residual, from a confusion in which the d-depth limit had been taken as the distance between the child and the board state, and that it should not stand. In principle the distance between a prior and the child it denotes cannot be more than the certified distance from the proof tree that exhausts coverage, denoted by the d-depth ply proof tree limit certification.

26. **Exhaustive coverage, and full coverage at limited depth.** (1 December 2026) The designer states that exhaustive coverage is as Syzygy understands it, each board state resolved into storage to the depth required to resolve everything under force. Full coverage at limited depth is that the priors, and the children their proofs navigate to, are bounded to a depth at which the engine searches to navigate between priors anyway, and that depth is variable, dependent on the board state and the distance to the child prior. Where a board state lies in a gap, the proof tree is constructed until the path resolves. Coverage is bounded by the distance to the child or by the irreversible segmented boundary (survey goal file, statement 62).

27. **A board state that is not a prior, resolved by a proof tree no deeper than the maximum distance.** (1 December 2026) The designer states that the proof tree needed to resolve a position that is not a prior is no deeper than the maximum distance between a prior and its child among the priors, provided full coverage is certified. The routing it finds covers that board state, the prior reached and its child, and play continues along it (survey goal file, statement 63).

28. **Resolving the tree is ruling out by pruning, and a tree in which no prior resolves under optimality is a draw.** (1 December 2026) The designer states that the proof tree, which may cover several priors, is analysed for optimality by pruning it, as in EC 10 and EC 30 (survey goal file, §5; statement 64).

29. **Candidates that resolve optimally are equally viable within the certified bound, and the trail sum is not required.** (1 December 2026) The designer states that several priors resolving within the pruned proof tree are equally viable if they navigate the priors optimally to the outcome the priors dictate, and that the trail sum is not required for the survey, though it can be held as an integrated specification (survey goal file, statement 65).

30. **The pruned proof tree is for use, progression is separate, and an unresolved board state draws by repetition.** (1 December 2026) The designer states that the pruned proof tree is used to search between priors and that the progression of priors, with its changing d-depth limit, is a different thing, and that where no candidate resolves the engine can play an outcome it is uncertain about, which emerges as a draw under repetition (survey goal file, statement 66).

    Rests on: survey goal file, statements 32, 56 and 57.

---

---

## 7. Size of the two stores per board state

The session's record (7 December 2026), made at the designer's direction (cost model §1, item 28; method in cost model §2, items 13 and 14). Counted from the files of a finished run and of the reference. It holds only under the settings below.

**Settings and who chose them.** Window 8 (the designer), spacing 2, phase 2 on. All boundaries of materials up to 4 men. The way an entry is written, the numbering of board states and the folding are the session's choices in the code (variable fronts). Machine: the session's cloud machine, 2 cores, 7.8 GiB. Reference: the published win/draw/loss files and distance files for the same materials, compressed. The survey's files are not compressed.

**Folding applied in the survey.** Without pawns the eight board symmetries; with pawns the left and right mirror once, on the name of the boundary; like men of one colour interchangeable. 24 of the 2,030 boundaries with pawns are their own mirror, and are not folded further inside. *Added later on 7 December 2026: they are now folded inside (§10). The figures of this section are from before.*

**Coverage.** N = 134,832,723 board states. The survey answers whether a side forces a win. The reference answers win, draw or loss, and its distance files a distance, under the 50 move rule.

**The entry.** R = 1,664,347 priors, so f = 1.23% (one prior for 81 board states). Average bits: key 21.6, child 17.8, distance 4.0, marker 1.0; c = 44.4.

**Bits per board state.**

| Store | Bytes | Bits per board state |
|---|---|---|
| Survey priors files, as written | 9,298,232 | 0.552 |
| Reference, win/draw/loss | 1,262,704 | 0.075 |
| Reference, win/draw/loss and distance | 4,346,656 | 0.258 |

**Break even for the survey.** At this f, an entry of at most 20.9 bits (against both kinds of file) or 6.1 bits (against win/draw/loss alone). At this c, a share of at most 0.58% or 0.17%.

**By group, 4 men.**

| Group | Board states for one prior | c | Break even c, with distance | Break even c, without |
|---|---|---|---|---|
| Without pawns | 35 | 44.8 | 14.7 | 1.7 |
| With pawns | 397 | 41.8 | 62.6 | 35.9 |

The break even figures are the reference's whole size divided by R. With pawns the survey's files also carry many small headers, 1,177,034 bytes in all.

**Not in these figures.** The exit lists on the generator's side, 477,108,510 bytes as written, which the total held off the machine includes (cost model §2, item 11). A window that reaches an exit moves certainty from the priors into those lists. Also not measured here: what is held, what is fetched and the time.

**Calculated, not built.** With each key written as the gap from the key before, the priors would take 6,141,422 bytes (about 29.5 bits an entry).

*Note added 7 December 2026: since written out and built. See §9.*

---

## 8. Writing the child as a choice among those within reach

*Read with this note, added 7 December 2026: the figures of 37.3 and 22.4 bits below leave out what is needed to find where an entry ends. Written out, B takes 41.5 bits an entry and A with B 27.2 (§9).*

The session's record (7 December 2026), made at the designer's direction. It follows survey goal statements 32, 55 and 89: the child stays as the anchor, and only how it is written is in question. **Calculated from the built priors. Nothing is built or tried in play.**

**The writing considered (the session's).** From the prior's board state, make every legal move of both sides out to exactly the stored distance, within the boundary and into its winning exits. Take the priors and end conditions found there, in a fixed order, and write which one is the child. The reader rebuilds the choices first, so it knows how many there are and how wide the field is.

**What was counted.** Settings and files as in §7 (window 8, spacing 2, phase 2, up to 4 men; same machine). 336 of the 2,060 boundaries have priors. Up to 300 priors were taken from each, evenly spaced in key order, 34,850 in all, and weighted to the 1,664,347. Stored distances run from 2 to 8 plies. A separate counter, not part of the program's code, which it only reads. In every case taken, the true child was among the rebuilt choices.

| | All | Without pawns | With pawns |
|---|---|---|---|
| Choices, mean | 10,341 | 10,522 | 9,109 |
| Child and marker as written now, bits | 18.8 | 18.8 | 19.0 |
| As a choice, bits | 11.7 | 11.7 | 11.4 |
| Entry as written now, bits | 44.4 | 44.8 | 41.8 |
| Entry with the choice, bits | 37.3 | 37.7 | 34.3 |
| Board states walked to rebuild one prior's choices, mean | 150,940 | 164,082 | 61,587 |

Bits for the choice, over all: a tenth need 8 or fewer, the middle value is 11, a tenth need 16 or more, the most is 18.

**Against the break even of §7** (20.9 bits, win/draw/loss and distance). With the choice alone, 37.3 bits. With the choice and the keys written as gaps (§7), about 22.4 bits. Both calculated, without the index needed to reach an entry among gaps, and without compression.

**What changes with it.** The session's reading. None of these is measured.

| Cost model item | Effect |
|---|---|
| Total stored | Down, as calculated above |
| Time in use | Up: the walk above for each child read. Not timed |
| Fetched | Likely up where priors are held off the machine, since the reader must find which board states reached are priors |
| Held on the machine | Some more, for the walk |
| Building | A further pass to write the choices. A change in which board states are priors changes the choices, so entries would be written again |
| Coverage | The same child and the same priors, so unchanged in principle. Not tried |

As the present build plays, the value of a prior is found by following child after child to the end of the chain, so each link would need its own walk unless its result is kept.

**Not counted.** A narrower rule for what is within reach, which might leave fewer choices.

---

## 9. Routes measured: the key as gaps (A) and the child as a choice (B)

The session's record (7 December 2026), at the designer's direction. The process is that of the cost model, §2 item 15. The measuring code is not kept in the program, so what it did is described here.

**Held the same.** The settings, cases and machine of §7. The same priors, each with the same child, in every route. Layouts and the block of 64 entries are the session's choices.

**How each route was written.**
- **Now (before A).** Key whole, marker, child as a row or record number, distance. Every entry the same width.
- **A.** Entries in key order in blocks of 64. An index holds each block's first key and where the block starts. Each further entry holds the gap from the key before (its length less one in zero bits, a one, then its lower bits), followed by marker, child and distance as before.
- **B.** Marker and child replaced by which one the child is among the priors and end conditions reached from the prior in exactly its stored distance by any legal moves of both sides, in the order of their numbers. One width for a block, the widest needed in it, since otherwise a reader cannot tell where an entry ends.

**How it was checked and timed.**
- Size: A written for all 1,664,347 entries. B, and A with B, on 30,581 entries (up to 4 blocks a boundary), weighted.
- Read back: A, every entry. B, 300 reads spread evenly over the priors, finding the child by a walk with moves made when asked for, as play makes them: all 300 gave the stored child.
- Time to read one entry: 20,000 reads a boundary, weighted, for now and A. For B, the 300 walks.
- Entries one move needs: for each of the 800 saved starting board states, the search between priors run once, counting the priors it met and those further along their chains.

| Route | Bits per entry, with index | Entries and index, bytes | Over the reference (with distance) | Time to read one entry |
|---|---|---|---|---|
| Now | 44.4 | 9,233,000 | 2.12 | 0.14 µs |
| A | 30.1 | 6,261,000 | 1.44 | 0.41 µs |
| B | 41.5 | 8,625,000 | 1.98 | 0.2 s (middle 0.05 s, longest 3.4 s) |
| A with B | 27.2 | 5,657,000 | 1.30 | 0.2 s |

Break even is 20.9 bits (§7).

**Entries B has to read for a move.** None for 455 of the 800. For the other 345, the middle number is 2,058 and the mean 3,719. At the mean walk that is about 7 minutes for the middle one: an estimate from the two measurements, with nothing kept from an earlier move.

**Balance.**

| Step | Storage saved | Time added to each entry read |
|---|---|---|
| Now to A | 2,970,000 bytes | 0.28 µs |
| A to A with B | 605,000 bytes | 0.2 s |

**A in the program's code** (survey goal statement 90).
- All 2,060 priors files rewritten: 1,664,347 entries read back the same, at 30.1 bits with the index. Files 9,298,232 bytes before and 6,343,602 after, headers included: 2.14 and 1.46 times the reference.
- The 28 boundaries of 3 men built again from the start gave the same priors and the same files as the rewrite. Their state check: 367,868 board states, 0 false and 0 missed wins.
- The 800 games: all mates, and the same moves, board states walked and boundaries in every game.

| In the 800 games | Before | After |
|---|---|---|
| Held on the machine, counted as the file, middle / largest, bytes | 24,418 / 1,787,187 | 18,540 / 1,189,711 |
| Pages read, middle game | 57 | 53.5 |
| Time for all games, one run of each side by side, seconds | 1,563 | 1,571 |

This build loads a boundary's file and unpacks it, as before, so the memory actually used in play was not changed or measured, and the time to read from blocks (0.41 µs) is not what play does. Reading single blocks is not built.

**Not measured.** The reference's time for the same answers; what is fetched where priors are held off the machine; anything beyond up to 4 men at window 8 and spacing 2. Coverage is not the same as the reference's (§7).

---

## 10. Answers held as differences, and the fold inside a mirrored boundary

The session's record (7 December 2026), made at the designer's direction (survey goal statement 92). The answers are one bit per board state, whether the side surveyed forces a win. They are the generator's storage and not the priors. It holds only under the settings below.

**Settings and who chose them.** Window 8 (the designer), spacing 2, phase 2 on, n move rule 50. All boundaries of up to 4 men. Blocks of 16,384 numbers, deflate, at most 2 differences in a chain, and the bases tried (one pawn a step further on; for en passant, the same boundary without it): the session's. Machine: the session's cloud machine, 2 cores, 7.8 GiB. 2,044 boundaries were built again from the start. The 16 other boundaries without pawns, whose construction the change does not touch, were repacked from the earlier run.

**Correctness.**
- 187,791,239 board states against the reference's win, draw and loss: 0 false and 0 missed wins.
- Against the earlier run's answers: 263,865,768 numbers compared, 0 differences.
- 6,108 answers read one at a time, from their blocks only, equal the earlier ones.
- 108 games started in the folded boundaries and those that lead into them all ended in mate.

**Bytes of the answers.** The same blocks and packing in every column but the first.

| Boundaries | Not packed | Each on its own | 1 difference in a chain | 2 (built) | Any number |
|---|---|---|---|---|---|
| With pawns, 2,016 | 20,631,552 | 4,524,096 | 3,501,973 | 3,143,908 | 2,749,501 |
| En passant, 14 | 14,336 | 1,604 | 1,604 | 1,604 | 1,604 |
| Without pawns, 30 | 12,329,856 | 2,301,265 | 2,301,265 | 2,301,265 | 2,301,265 |
| All, 2,060 | 32,975,744 | 6,826,965 | 5,804,842 | 5,446,777 | 5,052,370 |
| Blocks read for one answer: mean over boundaries, and most | | 1.00, 1 | 1.37, 2 | 1.73, 3 | 3.49, 11 |

- Most of the reduction from the unpacked size is the packing. Holding differences takes a further 20% off the packed size over all boundaries, and 30% over those with pawns.
- No en passant boundary was smaller as a difference.
- Unpacking one block took 6.1 µs on average, in memory. Fetching it was not timed.
- For the materials with pawns the reference's win, draw and loss files are 963,504 bytes, and say more than these answers do.

**The fold.** The 24 boundaries that are their own mirror now take half the numbers. The priors are the same in number (1,664,347). 2,057 priors files are identical to the earlier run's. In the other 3, whose exits lead into a folded boundary, keys and distances are the same and the child pointers are numbered anew, since the exit list names fewer board states. Exit lists: 476,940,920 bytes, against 477,108,510.

**Not measured.** The same differences for priors; other bases or operations; other packings and block sizes in a build; the time of an answer where blocks are fetched; anything beyond up to 4 men.
