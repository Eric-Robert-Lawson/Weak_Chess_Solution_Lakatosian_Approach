# Goal Documents: Open Fronts and What Is Set Aside

> Session proposal of 5 December 2026, for the designer's review. One place for what the goal documents hold as open, in the order of the files. Open here is deliberate: an encoding or choice left open is integrated specification and not a gap (survey 34). The last part is not open and not built: it is set aside deliberately for later goals. Nothing is closed or reworded by being collected here; whether an item is still open is the designer's to say.

**Contents, with the file each part came from.** The text of each part is unchanged from the original, apart from bracketed pointers of the form [now in the X file] after citations whose target moved. Section and statement numbers are the original numbers. Section references in a part that name no file mean the file the part came from, as it was; the index (§4) says where each section is now.

- From the goals general file: §2
- From the survey agnostic operation file: §8
- From the survey segment chaining file: §5
- From the survey empirical record file: §3 to §3.2
- From the survey goal file: §3
- From the survey implementation (the plan) file: §8 to §9

---

# From the goals general file: §2

## 2. What is open

None recorded yet.

---

# From the survey agnostic operation file: §8

## 8. Open, and left open on purpose

Left open on purpose: what the generator carries for an exit, where it is held, and the downstream reading (§4 rows 4 to 6) [chaining 26 to 30, 36]; the metric condition logic and the pawn, to be specified when a boundary that defines them is taken up, and before the survey is called agnostic [chaining 12, 16, 19] [Closed by the designer, 6 December 2026: survey chaining 41.]; the first point on the front for a chosen boundary [chaining 32]. Not built: the general generator of stage D (the first build is the stored list of KRvKR's capture exits, §7; the mates, the capture of the White rook and the metric exits are not generated as destinations, and no generator for another boundary); hosting off the window; metric conditions and pawns; chains of more than two boundaries in code; phase 2 for KRvKR; part-wise certification (outside the survey) [chaining §5; plan §8, §9 [now in the open fronts file]].

---

---

# From the survey segment chaining file: §5

## 5. Open, for the designer

Left open on purpose. Not blockers.

- **The metric condition logic, to be resolved before code and before the survey is called agnostic and generalizable (statements 12 and 16).** [Closed by the designer, 6 December 2026, with the metric layouts left to the variable front: survey chaining 41.] The class is stated (statements 16 to 21). What stays open, to be specified when the consideration arises: which metric conditions a boundary defines (castling rights, en passant, others), how a boundary states them and the rule by which a move or a capture changes M to M', how they enter the generator as predefined, and how the metric exits and the combined exits are generated from that rule.
- **Which metric cases are built, and in what order across them (statements 19 to 21).** Whether a boundary is built for the null case only, as in the run, or for every case it defines, and how the order of progression follows from the directionality of statement 21.
- **The pawn, to be covered by the designer later (statements 10 and 12).** Pawn placement and pawn moves as irreversible, pawn dependent conditions treated as a metric condition attached to a piece, and the capture exits scoped to what a pawn can immediately reach. Promotion, which changes the piece combination without a capture, belongs here: survey chaining 42.
- The detail of statement 6: what the generator derives for a non-terminal exit, and how it does so. Statements 26 to 30 give the frame (what is carried, where it is held, who does the work and when, as a balance under the cost model) and leave the choice open on purpose, as an explicit variable front.
- The capture counting is confirmed (statement 33). Statements 17 and 18 add neighbours that have the same piece combination and a different M, which that counting of capture neighbours does not include, and the count of those follows from the metric conditions the boundary defines.
- Whether the scope of stage D given in statement 32 is already specified enough for the general agnostic approach. The designer will determine this next. [Determined by the designer, 6 December 2026: survey chaining 41, in the chaining file.] The first point on the generator's open front, for a chosen boundary, is chosen when that boundary is taken up.
- The first build of stage D (statements 39 and 40, §2) is for the capture exits of KRvKR. Left open: the terminal exits and the capture of the White rook as destinations of a generator; the two ways of settling a tie in statement 40; hosting the list off the machine; a generator for another boundary; and whether this meets the scope of statement 32, which the designer judges. [Judged, 6 December 2026: survey chaining 41.]
- How the segment-specific parts that carry this are named behind the seam (plan file C42), and which workflow files change to accept them, if any.
- Whether the survey's derived condition for boundary board states (survey goal 79) is connected to the exits that enter other segments. Statement 79 says the condition is derived from the segment and from the resolution of the downstream components, and which board states of a segment are forced depends on which exits the downstream resolves as won. This is the session's observation from the wording of statement 79, and the designer has not stated that the two are connected.
- **What the ledger may take off the machine and bring back (statements 45 and 48; added 7 December 2026).** Downstream priors, and as an explicit possibility the current boundary's unfinished work. Whether to use it, for which parts of the work and when, is a programmable open front, a potential integrated specification weighed under the cost model (cost model 21 and 22). Whether and when to hold more than the ledger's work on the machine, in progression and in play, is likewise open, and additional storage may be required to progress priors (statement 50; cost model §1, item 25). What can be hosted off the machine has a practical limit, which is not an open choice (cost model §1, item 26).

---

---

# From the survey empirical record file: §3 to §3.2

## 3. What is not in the code, and what is to be resolved

### 3.2 To be resolved

Grouped as statement 9 gives them. The points under each are listed by the session.

**A. Generation and the spigot function.**

Specified (survey goal file, statements 27 to 31, 35, 36 and 40 to 47, and cost model file, §1, items 10, 13 and 14): the set is both kinds of exit of one irreversible segmented boundary, exhaustive and numbered, with a spigot function and its inverse, and the generation is architected so that both follow from it (27); what the generator puts on the machine the cost model is based on, and what is kept there and not deleted, is a measured cost weighed with the other savings of the operation, and what it holds off that machine is not counted against it (29 with its note of 7 December 2026; cost model file, §1, items 21 and 22); among the entries, terminal mates that are generated can give a saving and moves off the boundary give none, and the exits are enumerated either way (29, 30); where the Syzygy solution comes out ahead for a boundary, using it is optimal relative to what is available, and the work moves to the next boundary or other integrated specification options, which also changes in progression the storage window cost of the chain the segment sits in (cost model §1, items 10 and 13); the composition is fitted to each boundary, and what generalizes is the way of finding each solution (31); the nets are built into the generation and the spigot functions, and the boundary is the first integrated specification, with stalemates among the terminal conditions (35, 36); a condition the rules already decide is redundant and is not generated (§1, statement 11); the structure of the generation is the addressing, with room to optimize it (40); what is stored is the generator and its configuration, with specific regions generated and searched (41, 42); in progression segmented dependency units need not fit in the storage window, every exit is covered and certified only to limited depth, and the conditions can be held off storage and fetched part-wise (43 to 45); only what is worked on has to be in the window, and what the storage outside it is and how it is connected is deliberately variable (47). Each rests on the integrated specification named in its statement.

Open:
1. The composition: how the exhaustive list is generated, with the nets built into it, so that its structure is the addressing and the spigot function and its inverse follow from it. One composition has been shown for the demonstration's boundary (§0).
2. How the work goes back from a condition to the board states behind it.
3. The bit size of an entry, to be calculated, and the cost of what the generator and its configuration put on the machine, with what is kept there, weighed with the other savings (cost model file, §1, items 14, 21 and 22).
4. The number of conditions of a boundary, to be counted for each. It has been counted for the demonstration's boundary (§0).
5. Whether the engine's evaluator can aid in the generation, which the designer states he does not know (30 November 2026).
6. Whether a stalemate condition justifies its storage, or the evaluator resolves it without a prior. The designer states that the functional requirement of the spigot may make this not matter, and that his logic for that will follow (30 November 2026).
7. Whether a fetch from off storage can be relied on from where the evaluator runs, which the designer states he is not sure of. Not built or tested.

**B. Keeping, adding and omitting board states.**
1. Which board states are added, kept or omitted from the pool of a round.
2. How the priors as a whole are balanced for speed, storage and coverage.

Specified: what informs items 1 and 2 is the orientation of the priors under the time cost of each board state, as a matter of fitting constraints (§1, statement 16).

The order, full coverage first and then the optimization of orientation over all priors, and the testing of priors on another machine, are stated in the cost model file, §1, statements 19 and 20.

For the demonstration's boundary a first choice is made (§1, statement 14). It does not settle items 1 and 2 in general. How the arrangements are searched is a choice put in the plan for the code, which is not approved.

**C. The engine with priors.**
1. How the search is bounded between a prior and its child, so that a mate the engine settles on is not taken as resolved. Progression along the child is stated (§1, statement 17). A deviation departs from the child line and resolves in fewer moves than the child to a prior already resolved that fulfills it (survey goal file, statement 48), so it need not lie on the child line it left. A first approach to the search is stated (survey goal file, statement 51; §1, statement 22), and any other is integrated specification.
2. Removed, 30 November 2026, at the designer's direction.
3. How the check shows that the child or the destination is reached against every reply, with no better resolution within d (survey goal file, statement 22; goals general file, statement 31). What a check certifies is stated in §1, statement 15. How it is carried out is in the plan for the code, which is not approved.
4. Removed, 30 November 2026, at the designer's direction. Left open on purpose, below.
5. Removed, 30 November 2026, at the designer's direction. Left open on purpose, below.

The child marks the line on which the defending side is assumed to play optimally, and a deviation resolves in fewer moves than the child to a prior already resolved (survey goal file, statement 48). A choice between equally optimal priors holds as far as it is certified, so d is tracked (survey goal file, statement 49).

The routing of the coverage race and the chained dependencies is viewed through the search bounded between priors and the navigation of the priors, which is a different front from progressing them (survey goal file, statement 38). This bears on item 1 and does not say how the search is bounded.

In use, what a d-depth condition or child requires is fetched from off storage when required, so generation and the spigot are used on this front as well (survey goal file, statement 46).

**Left open on purpose, and not blocking planning.** The time t and the limit x (survey goal file, §3 [now in the open fronts file]). How the key and the header are written is deliberately variable integrated specification (survey goal file, statement 34), and the calculation of the bit size does not wait on it. How a child and a distance are written in an entry belongs to what a prior holds and its data format, which are integrated specification (goals general file, statement 15). Whether the search ends at a prior it reaches, a Syzygy one or a constructed one, or continues from it, is the goal's decision (goals general file, statement 18). What the storage outside the window is and how it is connected is deliberately variable (survey goal file, statement 47). How part-wise certification extends is an integrated specification the designer has not fully worked out (30 November 2026). It is part of the part-wise certification process, left open on purpose, and not a blocker. It covers what d records for a board state that only a composition of partial certifications certifies (statement 15), and which inputs are enough to regenerate a certification (EC 28, survey goal file §5). It is outside the scope of the survey goal, with its chaining of partial certifications (survey goal file, statements 53 and 54). The chaining of board state priors is part of the survey. An entry no longer holds the condition (survey goal file, statement 56).

---

---

# From the survey goal file: §3

## 3. What is open

Listed by the session, to resolve with the designer.

- t, and the configuration it holds under, waits until the end (goals general statement 30). Until then, runs use values labelled as test values and record the configuration.
- The limit x (statement 4).
- How a desired shape of the cost model is given, and how the closest configuration is presented where the shape cannot be met (statement 87). Not specified beyond statement 87, and left open for the build.
- Whether the two sides share search memory in play (bridge file, §3). The survey clears memory for each board state (statement 19), and in typical use of the priors the search results are dumped (statement 50). The 50-move rule is followed (`boundary_board_states.md` §7).
- How a prior loaded into a survey enters its loop, to see whether improvements can be made from the state of another prior (statement 59). Not specified, and left open on purpose.
- For later: testing that the defending side's late-count draws can be read at play without being recorded (goals general statement 32).
- For later, not a blocker: how existing priors serve as the reference where Syzygy does not reach, and whether the engine under test uses them in its own search there (statement 13).
- What numbering saves over a packed board state, and what it costs to compute (not measured; statement 14).
- Under the 50-move rule, the check needs the distance to the next capture, pawn move or mate (`boundary_board_states.md` §7), which is found by resolving the path. What that costs is not measured.
- Whether win and draw ever need telling apart where a goal looks ahead instead of following: a search that stops on an entry, or a check of the other side's priors (goals general statements 24 and 28). A goal that needs it adds it.
- Building looks ahead, so win and draw must be known there, in working data and not in the priors. Whether building needs only the next boundaries down is not shown.

Two technical points, put by the session and confirmed by the designer:

- In the Syzygy approach, the tables judge the moves while the engine's own search does not use them.
- Syzygy does not generally give distance to mate, only win, draw or loss and distance to the next capture or pawn move. This bears on statements 4 and 11.

On testing goals general statement 29, put by the session:

- The gain depends on how large downstream is compared with the boundary itself: likely modest without pawns, potentially large with pawns, where each pawn square is its own boundary.
- It could fail through too many exits to hold, landings that cannot be judged without going deeper, or choices that take more storage than they save.

The goal code of 29 November measures the engine alone.

The pruned proof tree approach as what judges a move is to be specified after the survey (statement 24).

---

---

# From the survey implementation (the plan) file: §8 to §9

## 8. Open, and left open on purpose

**Left open on purpose. Not blockers.**
- The values of t and the allowance, settled last [spec: goals general 30]. Runs use test values.
- What links a proof of exhaustive certification to a prior from outside it, with no storage added to the prior [spec: survey 73; C19].
- A condition derived from the segment that certifies boundary board states without enumerating the pruned proof tree, as KRvKR's 7 plies [spec: survey 79]. In general the condition is whatever the segment and its downstream resolution allow to be derived, and its form, a depth or a structural property, belongs to the segment. It is segment-specific and sits behind a named hook with the other segment-specific parts of the generalization block. It is the same open matter as the line above and C19. Stage C builds the hook only, because KRvK has no boundary board states, and no KRvKR derivation is written.
- Part-wise certification and how it extends, with its chaining of partial certifications [spec: the designer, 30 November 2026; survey 53, 54]. It is outside the survey (§9). This covers what d a result records when only combined parts certify it, and which inputs regenerate a certification (EC 28, survey goal §5). The session also counts under it whether a part holds beyond the count and history it was checked under. For the first run each board state is judged from a count of zero [spec: survey 19].
- What judges a move where no distance reference exists, left for after the survey [spec: survey 24]. KRvK uses the working distances.
- Whether a destination lies within the boundary or downstream, which is variable and not hard-coded [spec: goals general 23].
- What the generator carries for an exit into another segment, where it is held and who does the work and when, and the metric condition logic and the pawn, which are left open on purpose and kept in `boundary_board_states_f_p_survey_segment_chaining.md` (statements 8 to 31, §4, §5). They are to be resolved before code for the chaining and before the survey is called agnostic [C52]. [Closed by the designer, 6 December 2026: survey chaining 41.]
- What the storage outside the window is and how it is connected [spec: survey 47].
- How the generator is composed, an optimizable front for each boundary [spec: survey 28, 31; the designer, 30 November 2026].
- How the search between a board state and its child is done beyond the first approach [spec: survey 51].
- What a part-wise certification record holds and which inputs are enough to regenerate it: outside the survey, open, none built [C19; spec: survey 81; EC 28, survey goal §5].
- How a segment's parts are separated from the workflow's for any irreversible segmented boundary, an open integrated specification [spec: survey 69; §6].
- How the child reference is written in an entry, a row or another form [spec: survey 55].
- Whether the distance is used in telling a deviation [spec: survey 56, 57]. That the depth of the search between priors follows the distance is answered by survey 62.
- What progression keeps about the search between priors [spec: survey 50].
- How a prior loaded into a survey enters its loop, to see whether improvements can be made from the state of another prior [spec: survey 59]. Nothing in §6 builds it.

**Not yet given, tried or measured.** Entries 1 to 4, 8 to 11 and 13 to 17 are removed, and keep their numbers: 1, 8, 9 and 10 are left open on purpose (above); 2 is left for after the survey (survey 24); 3 is variable on purpose (goals general 23); 4 is answered (goals general 28); 11 is answered (record statement 17); 13 is answered (survey 48); 14 is answered (survey 51); 15 is answered (survey 50); 16 is answered (survey 54); 17 is answered (survey 63).

5. Whether a stalemate condition justifies its storage. The designer states that his logic on it will follow (record §3.2).
6. Whether a fetch from storage outside the window can be relied on from where the engine runs (survey 45). KRvK holds all of it in the window.
7. Build time and the time of trying changes. Neither is measured.
12. Narrowing candidates, resolved 4 December 2026 [spec: survey 76]: the set spacing along each branch of optimal lines gives the first candidates, which bounds the entries needed to roughly one for each spacing step of the side holding the priors. Candidates beyond it come from what the measure shows is uninformed. The pruned proof tree then raises the distance at specific priors where that stays within the allowance.
18. How the pruning of survey 64 is carried out in use, as its own piece of the use goal file. It is left variable [spec: survey 51, 66]. Survey 65 has candidates that resolve optimally equally viable within the certified bound, so what picks between them is not a gap. C31 is resolved against it and C28 is restated.
19. Resolved 4 December 2026 [spec: survey 82]. In general, the orientations of the conditions are the symmetry factor times the classes (8 without a pawn in the segment, 2 with one), the index costs log2(orientations) = symmetry bits + log2(classes) either way, and the list hosted off storage keeps classes only, with the symmetry attached to the entry's index. The number of orientations is still reported, since the index width depends on it. KRvK is the example: 36 classes, 284 orientations, 9 bits. Stage A prints both.
20. Where a class has fewer orientations than the symmetry factor, several symmetry labels name the same orientation. Whether to fix one canonical label is an open choice, since the index width does not change [spec: survey 82].
21. The construction as built sweeps all the board states of the segment in each round. How the same placement of the priors that must exist is found part-wise for a segment too large to sweep, and what the sweep costs in the ledger as progression scaffolding, is open [spec: survey 86; step 5, phase 1 as built].
22. Whether the session's reasoning on exactness (step 5, phase 1 as built) holds in the general case, and what it needs of the segment: a window of at least two plies, every condition numbered, and a segment whose won board states all resolve within the window. Awaiting the designer's judgement.
23. How a target shape of the cost model is given, and how the closest configuration is presented where it cannot be met [spec: survey 87]. Built as three limits and a list of the closest (C50), as a choice for judgement; the form of the shape is still open.
24. In the depth built mode some entries name a child that is not on a line where every move takes one ply off the distance, though the chain value is exact and nothing is slower (§6). Closed by the designer's judgement on 5 December 2026: expected, the child is equally optimal in plies to the mate. Recorded with what was measured, which is that these lines contain a move of the side holding the priors that gives a ply away and a reply that gives it back, not only choices among tied moves. Not a blocker, and the build is unchanged.
25. Whether stage B's certification check is to be applied to the priors of stage C (a pruned proof tree whose leaves are the priors), which would change stage B's meaning. Not built, by the designer's decision of 5 December 2026 (C51): stage C's exhaustive back-to-front construction may cover what it would find. To be taken up if another segment shows it to be needed, and for a segment with boundary board states (such as KRvKR), where the expectation is that a depth built survey resolves the forced sequences up to the draws and does not certify the draws, to be checked against Syzygy. No such segment is written yet.

**What KRvK cannot show:** a generated irreversible exit, or any dependency on a downstream boundary (record §0), and boundary board states. KRvK has none, since a bare king cannot win and so condition 1, both sides materially live, fails. Where a segment has them, certifying a position as one, or its draw, can need a proof deeper than d or the window. Those get no prior and no child, and are left as a region of choice for the native engine until a forced draw emerges [spec: survey 66, 71, 72].

---

## 9. Outside the survey, kept for later goals

Part-wise certification is progress and stays on record. It is outside the scope of the survey goal and is not part of it [spec: survey 53]. Nothing in this section is built in the stages of §6.

**Combining parts** [C20]

How part-wise certification extends is an integrated specification the designer has not fully worked out. It is left open on purpose and is not a blocker [left open; spec: the designer, 30 November 2026]. What a result records when only combined parts certify it, and which inputs regenerate it, belong to that process. The rules below are one choice and can be programmed differently.

A part shows a mate within so many plies, or no mate within so many plies.

| Side to move | Mate within n | No mate within n |
|---|---|---|
| The certifying side | One move reaches a board state shown mated within n - 1 | Every move reaches one shown not mated within n - 1 |
| The defending side | Every reply reaches a board state shown to mate within n - 1 | One reply reaches one shown to have no mate within n - 1 |

- Parts from any checks combine. Where two speak of one board state, the shortest mate shown and the longest "no mate within" shown are kept.
- Certification is full where a mate within n and no mate within n - 1 are both shown. The certifying side, to move, mates in an odd number of plies, so none within an odd number is also none within the next.
- An end with no mate, such as stalemate or the rook capture in KRvK, has no mate within any number.
- The table is written for a mate. For a forced draw with a destination it is read with the draw's destination in place of the mate, and the sentence on odd numbers of plies does not carry over [C20].
- **A small case** (the session's): a check of X shows no mate within 5 plies. Separate checks show that after one move of X, every reply reaches a board state that mates within 5. Together X mates in exactly 7 plies and that move is optimal. No single check went to 7.

**What a chain of partial certifications certifies** [spec: survey 54]. Logic that chains partial certifications to certify fully, so as to reveal a better route, is still potentially certified exhaustively only up to the full coverage of the part-wise certification that fits the updating of the board state's d-depth limit. How the process carries this out is left open.

**d, where parts are combined.** What d records where only the combination of parts certifies a result, as in the small case, belongs to the part-wise certification process [left open]. So does the question of which inputs regenerate such a certification.

**The trail sum** [spec: survey 65]. Following children and adding the distances gives the total plies from a prior to its destination. It is not required for the survey or for use, since optimality is certified only to limited depth and candidates that resolve optimally within the pruned tree are equally viable. It stays as an integrated specification, for instance to test whether a deeper certification would change a choice. Used across several compositions, the check has to map down dependencies across segments, which needs storage management in the general sense, with fetching from off the window [spec: survey 45 to 47]. The survey's report does not carry it, as removed on 1 December 2026 at his direction. It is not built in the stages of §6.

---
