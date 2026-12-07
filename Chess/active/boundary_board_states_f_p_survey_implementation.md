# F Goal: The Survey, Code Implementation

> Refactored on 5 December 2026 (session proposal, for the designer's review). Text is unchanged, apart from bracketed pointers of the form [now in the X file] after citations whose target moved. §6 (stages, with the commands the designer runs) is in the records file, §7 (choices C1 to C53) in `boundary_board_states_f_p_survey_implementation_choices.md`, §8 and §9 in the open fronts file and §10 in the provenance file. Where this file says §6, §7, §8, §9 or §10, the index gives the new place. §0 to §5 stay here.


**Status.** Begun on 30 November 2026 at the designer's direction, as the file the code implementation accumulates in. The plan in it is under review. Stages A and B are approved, built and run (2 December 2026, §6). Stage C is approved, was built in two parts and composed into one goal (C43), and was finished on 5 December 2026 as `survey_stage_c.zip` with its independent check (§6). The three stages were then composed into one goal, `survey_composed.zip` (§6, C51). What is not built is listed in §6. Nothing beyond stage C is approved for coding. [Pointer, 6 December 2026: the first build of stage D was then made at the designer's direction (C53), and survey chaining statement 41 records the designer's closure of the survey operation as agnostic.] Stages are judged one at a time (§6). It is a companion to `boundary_board_states_f_p_survey_goal.md` and `boundary_board_states_f_p_survey_empirical_record.md`. It changes neither, adds no primitive and does not touch the hard core. §7 notes the choices held against survey statements 60 to 65.

**Scope: the survey is one composition.** (Added 5 December 2026, the session's wording, from goals general statements 14, 15, 33 and 35.) This file concerns the survey, which is one composition of integrated specifications. Where it says 'the approach', 'general', 'agnostic' or 'required', it means within the survey composition, and 'agnostic' of the survey is the designer's word for its applying across boundaries and their metric conditions. The survey's choices (a boundary with its metric conditions M, exits of three classes, priors with a child and d, construction back to front) are requirements of the survey composition alone. Syzygy is another composition, and the lowest level of the program demands none of the survey's choices.

**Naming.** This file names the engine, Stockfish 19, and the pieces of the example, because it is the implementation of that example in that engine.

**Terms,** as in the core file (`boundary_board_states.md`). A boundary board state is an equilibrium position under optimal play: a draw is available, any deviation loses, and both sides are materially live. An irreversible segmented boundary is the segment the survey works in. The frontier of certainty is what the proof size window allows. The two ways of constructing priors are truth rooted and depth built [spec: survey 73].

**What the survey is** [spec: survey 58]. The survey creates the base initial prior from within whatever window is available, builds up from that point, and optimizes the priors systematically through a closed loop to emerge with the calibration wanted. When the loop gives no emergent change, the priors are optimized to what they were set to calibrate to. In this plan that is two phases [agreed]. Phase 1 starts from the conditions and the first spaced priors, with no use of what the engine resolves natively [spec: survey 77], and adds priors back to front from the conditions (mates, stalemates, exits) until every board state the survey can resolve is covered, each prior certified only to a limited depth d. That is the depth built mode; the truth rooted mode is below [spec: survey 72, 73]. Phase 2 holds that coverage and tries moving, replacing, removing and adding priors, keeping a change only if the entries or the search become cheaper, until no change is kept. The calibration is the settings of §5 (the window, the depth of the navigation, the allowance and the limit for judging coverage), so another calibration is another fixed point [agreed]. The priors cover the space fully at a limited depth whatever the engine natively resolves, and play through them is navigation between certified priors, with no shortcuts and no choice made by an engine [spec: survey 60]. The depth of a search between priors follows the distance to the child, and from a gap it is built until the path resolves, which takes no more than the largest distance among the priors where full coverage is certified [spec: survey 62, 63]. A survey can also be given a prior to start from, to see whether improvements can be made from the state of another prior [spec: survey 59].

**Where the survey ends** [spec: survey 53, 58, 59]. The survey's operation ends at the fixed point of its own loop under its calibration, and at the frontier of certainty: board states that need more than the proof size window, and equilibrium draws beyond d, are reported and not resolved, and part-wise work on them is not the survey [spec: survey 72]. Past that, later goals, composed in the variable goal front, can load its priors and progress them with other aims, and play uses the finished priors (step 6). Loading a prior into a survey, to see whether improvements can be made from the state of another prior, is not excluded, and that is deliberate. In this file "progression" means changing priors toward a calibration [agreed]. The survey's loop does this for its own calibration, and a later goal does it for its own.

**Scope of the survey** [spec: survey 53]. The survey is the loop of §4 and the orientation calculations for priors and board state understanding, as a surveying operation. It generates initial priors. Later goals, composed in the variable goal front from F and P, can load them and progress them with other aims. Part-wise certification, with its chaining of partial certifications, is not in its scope, and what was worked out on it is kept in §9. The chaining of board state priors, which reaches mate beyond one window, is part of the survey and the survey depends on it: lines of a check end at certified priors, a fresh window starts at each, and play follows child to child [spec: survey 9, 54].

**Marks.**
- **[spec]** the designer's statement, cited.
- **[agreed]** the session's proposal that the designer agreed to.
- **[C1], [C2]** and so on: the session's choices, listed in §7, not yet confirmed.
- **[source]** read from the engine source and not run.
- **[left open]** deliberately left open as integrated specification. Not a blocker.

Citations: "survey" is the survey goal file, "record" the survey empirical record, "goals general" the goals general file, "construction" the construction file, "cost model" the cost model file, "exact check" and "EC" the statements of the retired exact check goal file, held in survey goal §5, "engine integration" the engine integration file.

---

## 0. How this file is used

The session's proposal, for the designer to correct.

1. The designer's statements stay in the goal files and the record. This file holds how the code is to carry them out.
2. The plan follows the six steps of record §0. Each step gives the general case, how it reduces in KRvK, what the code does, and what shows it works.
3. A choice stays marked until the designer confirms it. It is then marked agreed.
4. Code is written only for what the designer has approved, one stage at a time (§6).
5. An integrated specification fixed in the code is marked in its comments as a variable front, which can be changed depending on the irreversible segmented boundary [spec: chaining file 34, 5 December 2026]. The marks were added on 5 December 2026, as comments only, to the files of stages A to C, the composition and KRvKR, each headed `VARIABLE FRONTS FIXED IN THIS FILE` with a row of §4 of the agnostic operation file (`grep -n "VARIABLE FRONT"`), and new code carries them as it is written.

---

## 1. What gets written

New files in their own folder, `src/goals/priors/` [C1], run through the bridge. No change to the engine or the bridge is expected [source].

| File | Holds | Steps |
|---|---|---|
| `boundary.h` | The boundary configuration (the unit is a setting), board state numbers, folding | 1 |
| `conditions.h` | The numbered condition list, which is the generated set, nets as programmable attributes, spigot and inverse, as its own part | 2, 3 |
| `krvk.h` | The only file particular to KRvK: its configuration and net composition | 1 to 3 |
| `walk.h` | The walk back from the conditions | 4 |
| `priors.h` | The entry, the store, fetch counting, child trails | 5 |
| `between.h` | The navigation between priors: the pruned proof tree built with the move generator, its own part so another approach can take its place [confirmed 4 December 2026] | 5, 6 |
| `certify.h` | The certification check | 5 |
| `engine_runs.h` | What the goal does with priors during play, the navigation of `between.h`. Progression and use share it, so progression measures what use does | 5, 6 |
| `survey.h` | The progression pass: measuring, changes to the arrangement, reports | 4, 5 |
| `krvk.cpp` | The master goal file for progression, with its settings. In stage A a thin version that runs the checks | 1 to 5 |
| `segment.h`, `construct_truth.h`, `construct_depth.h`, `orient.h`, `measure.h`, `krvk_c.cpp` | Stage C as built (4 December 2026): the seam of C42, truth rooted construction, depth built construction, phase 2, the measures, and the master goal for stage C with its settings. `survey.h` and `engine_runs.h` are not built as files: their parts sit in these and in `between.h` | 5 |
| `krvk_use.cpp` | The master goal file for use. It loads the finished priors and carries the search between priors with its pruning, and cannot reach the check, the working distances or Syzygy [C25] | 6 |
| `check.py` | An independent check outside the engine | all |

The survey is applied agnostically of pieces, and bounds are configuration knobs [spec: survey 25]. The composition is fitted to each boundary [spec: survey 31].

---

## 2. Engine behaviour the plan relies on

All [source], tag `sf_19` with the final bridge patch.

1. The goal is not asked about the root on arrival. It is given the root when a search starts, where it can look up the prior there.
2. The goal can end a line on arrival, in the main search and at the end of a line, with its own value. What value reaching a prior is given is in step 5, under how play follows the child.
3. Removed on 30 November 2026. The child is read from the tree of the certification check.
4. The shortcuts found that leave a reply unsearched or search it less deeply can be switched off by the goal, except mate distance pruning and the ordinary cut-off of item 7.
5. The engine's own table probe is off when its probe limit is zero. The goal can still read the tables to check.
6. The engine's draw check covers the 50-move rule and repetition, and not insufficient material.
7. The search stops trying moves at a board state once one reaches the upper value it was given, and the goal cannot switch this off. Its search therefore does not give complete branches.
8. The search keeps results from one search to the next, and those that came through a prior depend on which child was the target. A goal can stop a kept result from being returned. The kept value also adjusts the evaluation, which that switch does not stop. A goal that drives its own searches can clear all of the kept results between them with the engine's own clear, the one a new game uses.
9. A goal that drives its own searches can set the depth of each. At the end of a line the engine goes on with captures and replies to check, and a goal can end a line itself on arrival there.

---

## 3. What a prior holds

| Field | Bits in KRvK | Mark |
|---|---|---|
| Its own board state number, folded, with the side to move | 16 | [C2]. How a key is written is deliberately variable [spec: survey 34] |
| d | from the certification limits that occur; none when truth rooted [spec: survey 73]; none at all in the survey composition [survey 88: the survey composition carries no d in the entry] | [spec: survey 32; construction 28; record reading 2 [now in the history file]] |
| Child | the bits of a row index plus a marker bit, or a class index of the generated set with its symmetry bits plus the marker (in general log2 of the orientations; KRvK: 36 classes, 3 symmetry bits, 9 bits) | [spec: survey 17, 32, 55]. A row index is one way to write it [C38] |
| Distance to the child, in plies | the bits of the largest count that occurs. The count follows from where the priors are placed, and cannot be more than the depth that prior's proof tree is certified to, which d denotes | [spec: survey 32, 56, 57]. How it is found is a choice [C39] |

An entry is its own board state number, d (not when truth rooted), the child and the distance. The code derives each size from the counts and the limits and does not fix them [spec: survey 30]. The child is smaller than the 18 bits of a full board state number wherever the rows number fewer than 262,144, which holds for KRvK, where the folded board states number 50,015 in all. The distance has no width fixed here: it takes the bits of the largest count that the arrangement of priors produces.

- **d** is the certification depth that is checked to determine the optimal move, and the optimality of the child is based on it. It is not the distance between the child and the board state, and it is not the engine's search depth. The certification check sets it, as the depth checked from that board state [spec: record reading 2 [now in the history file]; construction 28]. Optimality that requires certification outside that depth is expected, and this is what the limit denotes [spec: certification protocol, item 4]. It is tracked because a deeper check may show another choice better, which changes the child and the depth it is certified under [spec: survey 49]. Direction is not taken from d [spec: record reading 2 [now in the history file]]. The distance to the child is a different thing, and it cannot be more than the depth that the proof tree of that prior is certified to, which d denotes [spec: survey 56, 57].
- **Child:** the next prior on the line on which the defending side plays optimally, or the mate itself [spec: survey 17, 48]. It is held as a reference, to a row of a prior or to an item of the generated set, and not as a board state [spec: survey 55]. A change to the arrangement of priors can change the child of other priors [C26].
- **Distance:** the precise number of plies required to reach the child, held as a count and not as the moves [spec: survey 56, 57]. It is the depth of the proof tree that is created in play to navigate between the two priors, and it scopes the proof size between them. It replaces the condition, which an entry no longer holds. It is not d: d is the certification depth under which the child is the optimal choice, and the distance cannot be more than it [spec: survey 57]. It is not the working distance of step 4. How far apart priors sit follows from their placement, which the orientation of the priors decides under the time cost [spec: record statement 16]. How the distance is found is a choice [C39].
- **Destination:** what the child trail ends at, which is not held in an entry [spec: survey 17, 56]. For a side that can win, a mate. For a side that cannot, a forced draw with a destination, kept where it is not reached natively [spec: goals general 27]. It is found by following children to an item of the generated set.
- **Both sides** can hold priors. Each side's priors record its forced wins, forced losses are not recorded, and both sides use both [spec: record statement 18; goals general 24].

---

## 4. The six steps

### The loop

How the steps connect. Steps 1 to 3 give the conditions.

```
Conditions (mates, stalemates, exits)
   |  walk back, nearest first (distances only judge moves)
   v
MEASURE: the proof tree between priors, priors so far <-------+
   |  covered: nothing to do                                 |
   |  otherwise:                                             |
   v                                                         |
CERTIFY: every move walked to the limit d                    |
   |  lines end at a condition, a prior, or the limit        |
   |  (uncertain). No check's result is stored               |
   v                                                         |
PHASE 1: add priors until there is full coverage ------------+
   |
   v
PHASE 2: holding full coverage, re-evaluate every prior
         (move, replace, remove, add), measure, repeat

All of this is the survey's own progression, to the fixed point of its calibration.
Later goals can load the priors and progress them with other aims.
Then use: the finished priors only.
```

### Step 1. The boundary

- **General:** what irreversible moves have fixed, such as material, pawn squares and castling rights. It is the first integrated specification [spec: survey 36].
- **KRvK:** king and rook against king, no pawns, no castling rights.
- **Code:** a configuration the goal reads [spec: survey 25]. Numbering, the allowed folding and which moves leave the boundary follow from it. KRvK folds by eight symmetries [spec: survey 17].
- **Shows it works:** every number converts back to its board state, and folding and unfolding agree.

### Step 2. Conditions

- **General:** terminal mates and stalemates, and every irreversible move out of the boundary, in one numbered list [spec: survey 27, 36]. A pawn move is an exit like any other. The board state before each optimal exit is held, and a condition the rules show, such as mate, is not [spec: goals general 28].
- **KRvK:** 216 mates and 68 stalemates over every orientation. The rook capture is not generated, since the rules already decide it [spec: record statement 11]. In general, an exit needs no entry where the rules or the engine alone judge it [spec: goals general 28].
- **Code:** one list, with the index of a condition as its number [spec: survey 27].
- **Shows it works:** 216 and 68, each verified as mate or stalemate by the engine.

### Step 3. Generation and the spigot function

- **General:** generation and the spigot function are composed together, with nets as programmable attributes of the conditions, and the structure of the generation is the addressing [spec: survey 28, 35, 40]. Specific regions can be generated [spec: survey 42]. The conditions can be held off the window and fetched part-wise [spec: survey 45, 47]. What is fixed for any boundary is what a composition has to give: the numbered conditions, and a spigot function and its inverse composed with the generation [spec: survey 27, 28]. What a generator puts on the machine the cost model is based on, and what is kept there, is a measured cost weighed with the other savings, and what it holds off that machine is not counted against it [spec: survey 29 with its note of 7 December 2026; cost model 21, 22]. How the parts are composed is an integrated specification, an optimizable front fitted to each boundary, for whatever approach works best [left open; spec: survey 28, 31, 40 to 42, 67; the designer, 30 November and 2 December 2026].
- **KRvK:** a first composition, which is a placeholder under an integrated specification and not a decision [C5; spec: survey 67]. Two nets: a mate, where the defending king is attacked, and a stalemate, where it is not. A region for each net and defending king square. Within it, for each attacking king square, the rook squares from which the rook covers every square the attacking king leaves to the defending king, without standing on one of them. Everything is held in the window, said to be, and fetches are counted [spec: record statement 10].
- **Code:** the generator is its own part, so another composition can take its place. Counts for each region, found by generating it once, give the spigot function without holding the list. The inverse finds the region and confirms by the other direction.
- **Shows it works:** every number survives the round trip. The size of the generator is reported, with where it sits: in this example it is all in the window and is said to be [spec: record statement 10]. What a generator puts on the machine is the measured cost [spec: survey 29 with its note; cost model 22]. At this scale its efficiency is left to be improved after the code implementation [spec: survey 67].

### Step 4. The walk back

- **General:** the work goes back from the conditions [spec: survey 27]. What lies past an exit is already resolved downstream [spec: survey 2; goals general 29], and the walk starts from those exits as well as from mates.
- **KRvK:** the walk for White's wins starts at the mates.
  - Layer 1 is the board states with White to move that have a move into a mate.
  - A board state with Black to move joins when every reply is already resolved.
  - The board states with a White move into it, not yet reached, form the next layer.
- **Code:** only reversible moves are stepped backward, since an irreversible one is an exit. The engine cannot step backward from an arbitrary board state, so the goal does it and confirms each step by playing it forward in the engine [C6].
- **Both sides:** the side with only the king cannot win. Its move is judged by whether it keeps the draw, which the same working data shows. Draws with no destination are left unresolved [spec: goals general 27].
- **Working data:** the layer is the distance to mate, used only to judge moves. It is not d, and it is not the distance to the child that a prior holds (survey 56), which the certification check finds. It is not stored in priors. In the example it is a table over every board state, kept apart in the ledger as scaffolding. This is the depth built mode. Truth rooted, it is the truth the priors are rooted in [spec: survey 73].
- **Shows it works:** all 21,959 folded board states with White to move are reached [spec: survey 17, 44], the longest at 31 plies (32 counting Black to move), in agreement with Syzygy.

### Certification: the protocol

This is for certification. It serves steps 5 and 6.

**As the designer states it** (review of 30 November 2026, kept close to his words; record statement 15 and EC 30 (survey goal §5) hold it closer, and are the reference)

1. Where the engine chooses a sub-optimal move, a proof tree from that board state, exhaustively covered within the d-depth limit, resolves the optimal move, with closure and certainty of optimality.
2. That proof tree also gives the proof tree for all its deviations.
3. The tree covers radially to the d-depth limit, and may or may not cover existing priors.
4. Optimality can be certified within the limit while some branches remain uncertain. Optimality that requires certification outside the limit is expected. This is what the d-depth limit denotes.
5. By expanding the limit, finding proven optimal routes within it and chaining them, the overlaid proof trees compose into an understanding of coverage.
6. Partial certifications from board states at various depths can be combined with others to give full certification.
7. Certifications can be depended on, and recorded as certifications that are proven by regenerating them.

His earlier statements on the same: EC 6 (partial certification), EC 10 (part-wise where the full tree does not fit) and EC 28 (trees regenerated from their inputs, with a catalog of inputs outside the priors' storage), all in survey goal §5, and goal work file §3 reading 1 [now in the history file], which reads EC 24 to 26, not held. These predate the bridge and give general ideas.

Combining partial certifications into a full one (item 6) is part-wise certification. It is outside the survey and kept in §9 [spec: survey 53, 54].

**When a check is run**
- A play may be sub-optimal [item 1]. The check shows whether a better route can be certified within the limit, and if one can, that board state is not covered [C30]. In KRvK this is any move that does not keep the shortest working distance.
- Where it does not certify, the limit is expanded, up to the window [item 5; C16].
- A prior is removed or moved: the certifications that ended on it are checked again [C19, C26].
- To verify a recorded certification, and otherwise it is not repeated [goal work file §3 reading 1 [now in the history file]].

**The check** [C17]
- **General:** from the board state, every move of both sides is walked to the limit. None is skipped, including after one that works. A line ends at a condition, which is a terminal condition or an exit to an already certified downstream board state or one the rules decide, at a prior or a recorded certification, or at the limit, where it is uncertain. A recorded result, a prior's included, ends a line only where it answers for the plies the check has left, so that nothing better than what it shows can be found within them. One checked less deeply than that does not end the line, and the check walks on [C17; spec: survey 22].
- **KRvK:** mate, stalemate, the rook capture, a certified board state, or the limit.
- The engine's move generator makes the moves. Its evaluator does not enter. Its part is in play, which is what triggers a check.

**What one check gives**
- For the board state: the route shown within the limit with every reply covered, if there is one, and the branches left uncertain [items 1 and 4].
- For every board state in the tree: the same, to the depth checked from it, which is less than the depth of the whole tree [item 2; C18].
- Which existing priors the tree reached [item 3].

**Certified within the limit, and full**
- **Within the limit:** a route with every reply covered, and no better one that can be certified within the limit. Uncertain branches do not prevent it. A better one that needs more than the limit is expected [item 4], and a deeper check can revise the choice [spec: survey 49].
- It is not accepted while a better resolution within the limit exists [spec: survey 22]. In KRvK the working distances check the code: a mate of no more plies than the limit that the check missed means the check is wrong, and a shorter one that needs more does not reject the certification [C22].
- **Full:** no uncertain branch can hold a better route. Showing it by combining parts from several checks is outside the survey (§9).
- **Why there is a limit:** the storage window. Chaining priors reaches certainty beyond it, each step certified as optimal within the limit. Every prior resolves a route to mate, or to its destination, while a better one may lie past the limit. This is a deliberate architectural choice, full coverage with limited depth in place of exhaustive coverage [spec: construction 20, 21; survey 4, 9, 44; the designer, 30 November 2026].

**Part-wise certification records, outside the survey** [C19; spec: survey 81]
- The survey keeps no catalog of certified board states. Storing them forces full coverage and is Syzygy's storage limit. A board state that is not a prior is generated from the priors when needed.
- Records matter only for part-wise certification, where a board state needs several parts of several proof trees and a record lets the certification be derived again [spec: EC 28, survey goal §5]. That is a different goal that works from what the survey outputs.
- Which inputs are enough to regenerate such a certification is left open [spec: EC 28, survey goal §5]. None is built.

**d in the survey.** Each prior is made from a single check of its board state, and d is the depth checked from it. What d records where only combined parts certify a result is kept in §9.

### Step 5. Priors, arranged

The survey and the construction of priors are one pass [spec: survey 21]. All of it is the survey's own progression of priors, to the fixed point of its calibration ("Where the survey ends", at the top).

**Two ways to construct priors** [spec: survey 73; the designer's terms, 4 December 2026]. *Truth rooted:* the priors are rooted in exhaustive certainty, such as a tablebase, so the entry has no d. Coverage is complete from the start and there is no phase 1. Construction goes back to front from the conditions, as in the depth built mode: a set distance is chosen for the child metric, priors are placed that distance from the conditions, and each next set that distance further back, with the child and distance taken from the truth. The truth already holds every prior in exhaustive form, so this converts them into spaced priors [spec: survey 74]. Pruning then follows, where pruned proof trees re-derive a prior, which is the orientation logic of phase 2. In KRvK the truth is the stage B working distances, which agree with Syzygy. The truth source is itself a burden on storage, so it is fetched part-wise from outside the window as the conditions are, and in the ledger it is progression scaffolding and not carried in use. A White-to-move board state reaches a mate in an odd number of plies and a prior reaches its child in an even number, so the first distance from the conditions and the spacing are two settings [session note]. *Depth built:* no ground truth. Certainty comes from pruned proof trees to d, chaining priors back to front and raising d. Phase 1 and phase 2 below are this mode, and the rule for adding applies. The orientation logic exists in both. Where an approach decoupled from exhaustive coverage later certifies full coverage by exhaustive chaining over all priors that are not boundary board states, d is redundant for those priors, with a proof linked from outside the prior and no storage added to it [C19, open]. Stage C is calibrated for both, as a setting for the source of truth.

**What decides a prior** [spec: record statement 16]
- Resolving the search between a board state and its child is a time cost of evaluating that board state. It is part of the balance, because the matter is fitting constraints.
- What is costly to rederive depends on where the priors are placed and on the cost of bounding the search between them. What is decided is the orientation of the board state priors for the cost model.
- A prior placed well, neither at the immediate neighbour nor at the far end of a proof tree, segments the work, so the child is reached without regenerating the whole tree.
- Existing priors are evaluated for whether they would benefit from change, after full coverage is established [spec: cost model 19].

**Earlier statements that bear on it** (the construction and engine integration ones were recorded before the bridge)
- Keeping or omitting is decided by the cost to derive the certainty (construction 34).
- For speed, distance is the proof size between two points of resolution, and not a count of moves (construction 37).
- The fewest board states that close the gap are added (construction 33).
- Reachable as a proof tree does not mean the engine resolves it at an effective speed (construction 38).
- Removal always costs. What is not difficult to derive is removed and what is difficult is kept (engine integration 13).
- A prior is judged relative to the others (goals general 19, 20).

**Constraints, and what is minimized** [agreed: record statement 14; spec: cost model 19]
- Full coverage and a time allowance for each board state are held. Storage is minimized.
- Cost is a measurement between speed, storage and coverage, and is not one number [spec: survey 61; cost model 18, 19]. Storage: what entering a board state into the priors costs. Proof tree: what resolving optimal pathing to the child requires. Speed: the time to resolve that proof tree between priors in play. Coverage: what is lost if a change of orientation leaves full coverage out of reach of the priors alone. How each is measured in the code is C23.

**How play follows the child, and a deviation** [spec: record statement 17; survey 17, 32, 33, 48]
- The child informs the next prior. Reaching it, the next child is that prior's child. This is progression along the child line, and it needs no board state number held in a prior [spec: record statement 17, revised 1 December 2026].
- The child line is the one on which the defending side plays optimally. A deviation departs from it, and resolves in fewer moves than the child to a prior already resolved that fulfills it [spec: survey 48]. It has left the child line, so it need not lead where that line leads. From the prior it reaches, that prior's child is followed, toward that prior's destination.
- Where the opponent plays sub-optimally, the search for the child enumerates what follows from the move chosen [spec: survey 48].
- **Code** [confirmed 4 December 2026, replacing C27]: a board state is measured by the pruned proof tree between priors, built with the engine's move generator and with no engine search and no evaluation, as the certification check is. Lines end at a prior, which carries its child and distance, at a mate, or at a draw. It goes no deeper than the largest distance among the priors, is scoped by the distance and d of the priors, and takes the optimal route by plies. No target is held and nothing is scored by an engine's count. Draws with no destination are left unresolved and held for integrated specification [spec: goals general 27]. Nothing is stored for this and d is not used.
- **Which prior is taken** [C31, resolved 4 December 2026]. Where several priors resolve optimally in the pruned proof tree, they are equally viable and any may be taken, since tied optimal routes all resolve under the same d [spec: survey 65, 71]. No rule is built to choose, and the two rules once held are not built as a setting. In progression speed is not the concern, so the full pruned tree can be enumerated, every optimal route seen, and one child chosen among them, with the distance to the one chosen [C39]. The code needs some fixed order among equals so that runs repeat. That is an implementation detail and replaceable.
- Measuring shows where a board state is not covered [C29, C30], and the arrangement of priors is what answers it.
- **The distance** [spec: survey 56, 57]. The child bounds the search, and the distance to it scopes the proof size between the two, so the understanding between priors is in the entry. The chaining of priors through children carries the route to its end, so no stored reference back to the mate or exit is needed. The depth of the search between priors is variable and depends on the board state and the distance to its child prior. From a board state in a gap, the proof tree is built until the path resolves and the optimal routing is understood [spec: survey 62]. It needs no more depth than the largest distance among the priors, provided full coverage is certified, and the route it finds covers that board state, the prior reached and its child, and play continues along it [spec: survey 63]. The tree may cover several priors, so it is pruned for optimality as in EC 10 and EC 30 (survey goal §5), and where no prior resolves under optimality the board state is not denoted a draw and is treated as one [spec: survey 64; C41]. How the pruning is carried out in use is left open (§8).
- From a board state that is not yet on a child trail, it takes up a prior that its proof tree resolves to optimally [C28, C31; bridge file, statement 13].
- A step backward does not progress along the child line, so measuring along child trails catches it. Each board state is measured both as a fresh start and as reached along child trails, including after the defending side departs from one [C29]. With search results dumped after each move, what differs along a trail is the child being followed.

**Baseline.** Dropped on 4 December 2026 [spec: survey 77; C36 replaced]. The survey does not depend on the engine's native moves, so no baseline of the engine at time t is measured in it, and statement 1 was stated prematurely. Where play meets a board state that the priors and pruned trees do not resolve, any move that they show does not lose is played, as survey 66 says. That is play and not survey.

**The two ways the engine is run**
- **Play, the navigation between priors** [spec: survey 33, 51, 60, 62 to 64; confirmed 4 December 2026]. It is the pruned proof tree between priors, built with the move generator, and not an engine search. No measure of what to try first is hard-coded. The depth is not fixed. It depends on the board state and the distance to its child prior, and from a gap the proof tree is built until the path resolves, no deeper than the largest distance among the priors [spec: survey 62, 63]. A prior reached ends the line [spec: bridge file, statement 11]. A line is not to rest on the depth limit, and where one does, full coverage is not certified [spec: survey 63; C41]. The engine's search, its switches for shortcuts and the set depth of 4 plies agreed earlier belonged to an engine search and are not used by this measure. The depth is a setting that follows the distance or is fixed (survey 70; §5). The engine's own search does not appear in the survey [spec: survey 77]. Any other approach is an integrated specification, held in its own part [left open].
- **What the depth of the search bears on:** a prior's distance to its child is the depth that reaching the child takes in play [spec: survey 57], and the depth of the search follows it [spec: survey 62]. How far apart priors sit therefore bears on what the search between them costs, which is how the placement of priors is decided. Measuring shows it.
- **Search results** [spec: survey 50]. In use, the results of a search are dumped after each move and not kept to speed later work. The storage goes to the frontier of certainty, and the work is done again. The navigation clears what it visited between board states, and measuring in step 5 does the same. The child being followed is a prior's child and not a search result. What progression keeps about the search between priors, to compute orientation, is variable. The first build keeps, for each board state, the searched positions and the priors reached (phase 1, step 1).
- **Certification check:** the protocol above, to a limit of up to the window of W plies. It uses the engine's move generator and not its search [C17].

Each board state is judged on its own, from a count of zero, with nothing carried over from another board state's judgement [spec: survey 19]. It is the anchor point of its own calculation, with no consideration to upstream, as if no prior informed its start, so that optimality is found by the proof tree (the designer, 4 December 2026). It is judged in the representative's orientation with the move unfolded [spec: survey 17]. A check starts from a count of zero.

**The rule for adding.** Every prior undergoes its own depth certification before it is added [spec: bridge file, statement 11; the designer, review of 30 November 2026]. Without a check covering that board state's own proof tree there is no prior and no d. That tree may be a branch of a larger check, to the depth checked from that board state [C18]. In the depth built mode no child, d or distance is taken from the working distances or from play. Truth rooted, a prior is not added to reach coverage, which is complete, and the child and distance come from the truth [spec: survey 73].

**What every prior satisfies**
- Its child is on the line of best defence in the tree that certifies it, d is the depth checked from it, and the distance is the number of plies required to reach the child [spec: survey 32, 48, 56, 57].
- A deviation resolves in fewer moves than the child, to a prior already certified that fulfills it, which need not lie on the child line it left [spec: survey 48], or to a board state the engine is certified to play correctly without one [spec: survey 1 [now in the history file]; goals general 7; confirmed by the designer, 30 November 2026].
- Its move is not accepted while a better resolution within the limit exists [spec: survey 22]. One that needs certification outside the limit is expected [spec: certification protocol, item 4].
- Of equal choices one is kept, and d is recorded so it can be rechecked [spec: survey 15, 49].

**Covered** [spec: survey 62]. A board state is covered when the priors and the navigation between them resolve it, shown by the play process of survey 85 [C30]: it is a prior, or it lies in a gap between priors and the proof tree built from it resolves the path to a certified child. That is bounded by the distance to the child, or by the irreversible segmented boundary. The route is the optimal one within the limit the run certifies to, up to the window [spec: survey 22]. A board state whose pruned tree has no prior that resolves under optimality is not denoted a draw, and is treated as one [spec: survey 64; C41], met in play by any non-losing move, and a repeated state draws [spec: survey 66]. The bound of survey 63 holds only where full coverage is certified, so measuring also checks, for every board state in the resolvable region that is not a prior, that its proof tree resolves within the largest distance among the priors, and where it does not, coverage is not certified [C41]. For the side that cannot win, it is covered when the draw it holds is kept. In KRvK a move that keeps the shortest working distance needs no check to be counted, and any other is judged by the certification check [C30]. Full coverage within the allowance means that every board state in the region the survey can resolve is covered and that the searched positions each took are within the allowance. The allowance is judged against what a search took and does not cap it [agreed].

**Phase 1, full coverage (depth built mode). Layers nearest first**
The gaps are certified back to front [spec: survey 83]. Before a prior is placed further upstream, every board state in the gaps between the priors nearest the conditions is certified, since a gap that slips through upstream rests on gaps that could have been caught earlier. Where a gap holds an optimal line that no chain informs, the gap is not covered and a prior is added there. In truth rooted mode this is a check of the truth source. What needs more than the window stays in the frontier and is reported [spec: survey 72].
1. **Measure.** Play each board state, for the side to move, with the current priors, by the process of survey 85 [C30], and compare coverage with what it was before the change. For the winning side, a slower move counts against coverage only where a better route can be certified within the limit [spec: survey 4, 22, 44]. A better route that needs more than the limit is expected, and is reported. Record whether it is covered, the searched positions, and the priors its search reached.
2. **Certify.** The certification check certifies the entries of the candidates and of the existing priors, their d and their distance, expanding the limit up to the window [C16]. Its result is not stored. Where an entry does not certify within the window, board states further down are checked first, and then it is run again [C8]. Whether a board state is covered is not decided here. It is decided by the play of step 1 run on the arrangement as it stands, finished or not, so that every change is tested by play, and coverage is certified as progressed only when that play shows it [C30; spec: survey 85].
3. **Candidates.** The first candidates are placed by the set spacing along each branch of optimal lines, walking back from the conditions and the priors. Spacing is a starting orientation: a prior that violates it is a candidate wherever the measure shows an optimal line that the chains do not inform, and a whole branch may have to be enumerated to find it [spec: survey 76]. Board states throughout the tree are candidates, not only the one that failed. Each is certified by its own branch [C18, C21].
4. **Add.** Of the candidates tried, add the one that brings the most board states to covered for each added bit [C24]. As built, the priors that must exist are placed layer by layer instead, and adding one at a time by this rule is not built (C46, C49).
5. **Follow through.** Derive affected children and distances again, check again the certifications that leaned on what changed, through the whole chain upstream, and measure again the board states the change touches [C11, C26; spec: survey 75].
6. **Repeat** until every board state that certifies within the window is covered, or adding the prior would break the storage window or the allowance. What is left is recorded, in two kinds: board states that cannot be certified within the window (the frontier, survey 72) and board states left by a limit that was reached [C10].

**Phase 1 as built (depth built mode, 4 December 2026)** [spec: survey 76, 83, 86; C44 to C48, the session's choices below]. The priors that must exist are those that inform the deviations the pruned proof tree cannot reach from where it starts, and the code finds them in this way, which is stated in general and holds for any segment given to the workflow.
- The pruned proof tree to the window is run over the board states of the segment with the priors as its leaves, so every board state has a value to the window or none.
- Take a board state of the side holding the priors and a move of it whose replies are all resolved at the full window. The route that move gives is worked out from those full-window values. If it is better than the board state's own value, a better route is hidden: some reply is resolved at the full window but not within the two plies less that the tree has left to see it from here. The priors that must exist are the priors at those replies.
- The same is applied to a board state of the other side that the tree leaves unresolved, or resolves too high, though all its replies are resolved at the full window.
- Each round takes the lowest layer of hidden routes only, and the tree is run again. Spacing seeds are placed in each round only on board states whose values lie at or below that layer, where they are settled, so a spaced prior is never given a route that a lower layer is about to improve. Nothing is placed for a spacing's sake above it.
- After each round the entries already placed are made true again to the window (an entry is a claim, and it is only as good as the entries beneath it, C48). The rounds stop when no route is hidden and nothing is left to place.
- Covered, without a truth source: the board state is resolved by the tree and no route is hidden from it. The truth source of a segment judges the result and is not used to build it.
- What the spacing does here: it decides how many priors are placed beyond those that must exist. A spacing counted in moves of the side holding the priors spans twice as many plies, so a window shorter than that cannot hold a spaced prior, and a spacing past it gives the same arrangement as the largest the window allows. The window decides the largest distance of an entry.
- *The session's reasoning, offered for the designer's judgement and not yet a statement:* where every board state of the segment is resolved and none has a hidden route, the value of each is the best that can be had from it, by induction on the plies to the end of the line: a better route would need a reply resolved at a lower value, which the induction supplies, and the test shows it is seen at the full window. A won board state left unresolved within the window stays in the frontier (survey 72), and nothing is claimed for what lies beyond it. This is why a segment such as KRvK, covered without a gap, shows no deviation from the truth source [spec: survey 86].
- *Cost the session notes:* the construction as built sweeps all the board states of the segment in each round (working memory in proportion to the segment times the window). It is working data and is not stored, and it belongs in the ledger as progression scaffolding. For a segment too large to sweep, how the same placement is found part-wise is open (§8 item 21).

**Phase 2, orientation (both modes). Full coverage is held** [spec: cost model 19]
1. For every prior, the existing ones as much as the new, try moving it, replacing it or removing it, and try additions.
2. A change is kept only if full coverage holds within the allowance, and it takes fewer bits, or the same bits with fewer searched positions [C24].
3. Follow through as in phase 1.
4. Where a deeper check shows a better choice, the child and the depth it is certified under are revised [spec: survey 49; construction 26].
5. Repeat until no change is kept. Each kept change alters what the other priors are worth, so all are open to trial again.

**Phase 2 as built (4 December 2026)** [C47, C49]. Removal only: a prior is tried in turn, lowest value first, and taken out. The priors that pointed at it are pointed at its child, with the two distances added, only where the result stays within the depth of play. The change is kept only if no board state that was covered before is uncovered after and the bits are fewer. The set measured again is found on demand: the board states from which the prior is reached by the step back within the window plus two plies (two more, since the test for a hidden route reads the full-window values of replies), which is a superset in the sense of C26. Covered for this test is the play reaching the truth (truth rooted), or resolved with no hidden route (depth built). A cap on the tries per pass is a setting (0 for none, the default as finished; 3,000 in the first run). The table is kept as an incremental one: the value table applies a removal to the board states it changes, layer by layer, and can undo or redo it, so a try costs the board states it touches and not a sweep of the segment. It was checked to make the same decisions as the sweeping version (truth rooted, spacing 2: 40,170 tries, 2,945 removed, 358 s against 2.7 s). Moving, replacing for cost and adding as phase 2 operations are not built. Agreed on 4 December 2026 [C49]: adding to restore coverage and replacing to restore optimality are redundant where the priors that must exist are placed in phase 1, and phase 2 stays as the move toward a cost point. Moving and replacing for cost are built only if a configuration shows that removal leaves cost behind.

**Shows it works:** every board state that certifies within the window is covered or is reported, what needs certification outside the window is reported as such, and every child trail ends at its destination, a mate or an exit from the generated set.

### The configuration space and its selection [spec: survey 87; agreed 4 December 2026]

With the priors that must exist kept whatever the spacing, a run is a point in a space of configurations, and the rest of stage C is understanding the emergent options that make a viable solution and the cost of each.
- **Settings that vary:** the mode (truth rooted or depth built), the window, the spacing (and, truth rooted, the first distance from the conditions), the largest distance of an entry (the d-depth), the allowance that stands for t, and the tries of phase 2. Each configuration has its own t constraints.
- **What each run reports:** bits from the counts, the count of board states a play resolves (the difficulty, reproducible) and the time (emergent from it, the machine and its condition), coverage, and what phase 2 changed [spec: survey 61, 84; C12, C23]. Cost is not one number, and a configuration is compared with another on the cost model, never confirmed best absolutely [spec: survey 80].
- **Selection:** either several configurations are generated and compared, or constraints are set (a storage window, an allowance, a coverage held) so that the configuration sought emerges from set parameters where it can be configured, and the closest configuration possible is presented where it cannot [spec: survey 87].
- **Composition with the other fronts (5 December 2026):** these settings are one row of a chain of integrated specifications, with the boundary and its metric conditions, the generator's coverage of exits, what the generator carries for an exit, off-host storage and the symmetry choice, each of which changes what the next can reach and so the frontier that emerges. The chain is set out in `boundary_board_states_f_p_survey_segment_chaining.md` (§4, "How the integrated specifications compose here"), as the session's list for the designer's correction. Syzygy is one composition, and the program varies the configuration of the priors to see whether the frontier changes [spec: chaining file 31].
- **Built:** every one of those settings exists, and a run reports its point. They are macros at build time, so each configuration is a separate build.
- **Not built, and next [C49]:** the settings read at run time, a sweep over configurations that reports each point, a target given as constraints with the closest configuration presented, removal run without the cap on its tries, and the time reported against the machine and its condition.

### Progression and use

Two fronts with different costs and tolerances [spec: cost model 12, 17; goals general 26; survey 38, 46].

| | Progression of a prior | Using a prior for play |
|---|---|---|
| Purpose | Find, certify and arrange priors | Make move decisions with the finished priors |
| Direction | Back to front from the conditions | From the board state one is in |
| Work | Checks, trying placements, measuring | The engine searching between the board state and the child, with its results dumped after each move |
| Time | May be long, within what is allowed for progressing | Each evaluation fits its allowance |
| Storage | Generated and fetched part-wise, so dependencies need not all fit | The priors needed now. Downstream ones are fetched when play crosses. No search results are kept |
| Goal | Changes constantly | One arrangement, an understood fixed depth and a compatible engine |

- Progression is paid so that use fits its constraints. The allowance is a constraint of use, and progression arranges the priors until use meets it.
- The measuring in step 5 runs the engine as use would. Its time is a progression cost.
- The two costs are reported separately.
- The survey's loop is progression for its own calibration. A later goal progressing the same priors for another calibration is progression too, and is not part of the survey [spec: survey 53].

### Step 6. Use

- **General:** what play needs is fetched. Downstream priors need not be in the window. This is a different front from progression [spec: survey 38, 46; goals general 29].
- **KRvK:** nothing downstream to fetch.
- **Code:** its own goal file with only the finished priors, the generation and spigot needed to fetch them, the search between priors, and the engine [C25]. It certifies nothing for the arrangement and tries no placement. The move comes from the pruned proof tree between priors, with a depth that follows the distance, and where no prior resolves under optimality any non-losing move is played and a repeated state draws [spec: survey 62 to 64, 66]. It is run from every board state, clearing search results after each move.
- **Another machine** [spec: cost model 20; goals general 30, 31; survey 12]: t is coupled with the machine. Priors are tested again on the machine that hosts the engine, and may be adjusted for optimality there, which is phase 2 run on that machine. The settings and machine are recorded with each result. A certification walks every move, so more speed does not undo it. The depth setting is a knob there as well. Coverage within the allowance is confirmed again.
- **Shows it works:** use cost (searched positions, fetches, bytes) reported apart from build cost. Whether its moves were optimal is judged afterwards, outside it.

---

## 5. Runs, settings and report

| Setting | Values | Mark |
|---|---|---|
| Window W | 2, 4, 6, 8 plies | [spec: construction 20] |
| Spacing to the child | 2, 3 and 5 moves of the side holding the priors (4, 6 and 10 plies), and the first distance from the conditions | [spec: survey 74, 76]. Test values. A starting orientation, not a rule |
| Depth of the navigation between priors | Follows the stored distance to the child in the first build. A fixed distance between children is the alternative: it drops the distance from the entry, d stays with the prior, and it excludes resolving a deviation into another prior by the variance in distance. Not excluded in principle, and taken from a setting that can be either | [spec: survey 51, 62, 70]. Confirmed 4 December 2026. The 4 plies agreed earlier belonged to an engine search |
| Time t and allowance | t is the time given to each board state, emergent or capped, and places the priors. The allowance is the repeatable count of searched positions that stands for t in progression: 1,000, 10,000, 100,000, judged against what a search took. A test on the machine that hosts use converts between them | Test values [C12; spec: survey 78] |
| First run | W=4, depth following the distance, allowance 10,000 | [C13] |
| Limit for judging coverage | the limit the run certifies to, up to the window | [C30] |
| Mode | truth rooted (a truth source supplies the child and distance; scaffolding, not stored) or depth built (no truth source; d carried in the entry) | [spec: survey 73]. A setting of one goal [C43] |
| Phase 2 tries | The priors tried per pass, and the passes. 0 for no cap (the default); 3,000 in the first run | [C47, C49] |
| Configuration selection | A target shape of the cost model (most bits, most nodes per play on average, most in the largest play), the points that fit, and the closest presented where none does | [spec: survey 87]. Built as presenting, not choosing [C50] |

The report for each run:
- Priors, bytes against Syzygy; what the generator puts on the machine and what is kept there; and, on a line of its own, what it holds off the machine [spec: survey 29 with its note; cost model 21, 22].
- Searched positions and fetches, for progression and for use, kept apart.
- For each board state of either side, whether it is covered and the searched positions it needs.
- Changes tried and kept in each phase, and board states left uncovered.
- Coverage, priors and searched positions.
- Bytes of an entry and of the priors, from the counts, with the child and distance fields, and the largest distance that occurs [C38, C39].
- What phase 2 changed in bytes, searched positions and certified depth.
- Checks run, certifications within the limit and full, and what was left uncertain.
- Each deviation: board state number, move, thrown away or slower, distance before and after [spec: survey 18].
- Slower moves whose better route needs more than the limit, listed apart from what counts against coverage.
- The ledger of every part, in bits, with where the example keeps it, where the approach puts it, and how it grows [spec: survey 68].
- Once for the run: t, the depth setting, settings, build, and the machine's specifications and condition [spec: survey 12, 84].

Priors and the measurements are saved after each pass, so that a run can resume and later goals can load them [C15]. A survey can also load a prior to start from [spec: survey 59]. How it enters the loop is left open (§8).

---
