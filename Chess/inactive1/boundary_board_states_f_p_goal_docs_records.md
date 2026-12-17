# Goal Documents: Build, Run and Status Records

> Session proposal of 5 December 2026, for the designer's review. What was built, what ran, what a test showed and the status tables, taken out of the files that state the understanding. These are records of what happened as of their dates and change with every run. They are not the statements of the designer, which stay in the goal files. The status tables describe the layout before this refactor (for example goal work §5 speaks of §1 as copies); the index gives the layout now.

**Contents, with the file each part came from.** The text of each part is unchanged from the original, apart from bracketed pointers of the form [now in the X file] after citations whose target moved. Section and statement numbers are the original numbers. Section references in a part that name no file mean the file the part came from, as it was; the index (§4) says where each section is now.

- From the survey implementation (the plan) file: §6
- From the survey segment chaining file: §2
- From the survey agnostic operation file: §6 to §7
- From the survey empirical record file: §2
- From the survey empirical record file: §3.1
- From the survey empirical record file: §5
- From the goal work file: §4 to §5

---

# From the survey implementation (the plan) file: §6

## 6. Stages, and what the designer runs

Each stage stops for the designer.

| Stage | Covers | Expected | Waits on |
|---|---|---|---|
| A | Steps 1 to 3 | 216 and 68, every number round-trips, generator size | Done, 2 December 2026 (below) |
| B | Step 4, the certification check | 21,959 reached, agreement with Syzygy, a recorded certification reproduced by regenerating it, checks per second, and a ledger of every part in or outside the window [spec: survey 68] | Done, 2 December 2026 (below) |
| C | Step 5 phase 1 and phase 2, short mates first as a trial, then all | Coverage by layer for both sides, priors and where they sit, the frontier counted apart, bytes of an entry from the counts, in both modes | Approved 4 December 2026. Built, run and checked, 5 December 2026 (below). Not built: loading a prior into a survey (survey 59), moving and replacing for cost, a derived condition beyond its hook |
| A to C composed | Stages A, B and C in one goal, in sequence | Each stage's result PASS in one output, and the three independent checks agree on it [C51] | Done, 5 December 2026 (below) |
| D | Step 6, the runs of §5, and the test on the hosting machine | Use cost against progression cost | Stage C, C25 |

**Stage A, built and run (2 December 2026).** `boundary.h`, `conditions.h`, `krvk.h`, a thin `krvk.cpp` and `check.py`, with a README, as `survey_stage_a.zip`. It holds no priors and starts no search. The generator and spigot are a demonstration of principle and not a requirement of the code, marked so in each file [spec: survey 67]. The unit (rook, queen, bishop or knight) is configuration, KRvK is the stage and the others serve the scaling rows. The output on the designer's machine and in the session was identical, and `check.py`, which shares no code with the goal files, agreed on all 65 figures: 399,112 legal board states and 50,015 folded (21,959 White to move, 28,056 Black to move); 36 conditions folded (27 mates, 9 stalemates), and 216 mates and 68 stalemates over every orientation, by the engine's rules, python-chess and the generator; the spigot function and its inverse without failure at every stored depth.

The goal prints a ledger: each part in bits, where the example keeps it and where the approach puts it. For KRvK, the full list is 648 bits and the configuration 10, 80 and 112 bits at depths 1, 2 and 3, with 130, 13 and 1 net resolutions to find one answer (930 with nothing stored). The numbering's king-pair table is 5,544 bits, more than the whole list, the same for all four boundaries, and it can be computed and not held (C2, replaceable). Across the four boundaries the depth 2 configuration stays between 60 and 140 bits while the list goes from 90 to 2,790, and depth 3 grows with the list (1,035 bits for KQvK). Four small points are a shape and not a scaling law.

**Stage B, built and run (2 December 2026).** `walk.h`, `certify.h`, `krvk_b.cpp` and `check_b.py`, with a README, as `survey_stage_b.zip`. Stage A's files are unchanged. It holds no priors and starts no search. The walk back starts from the 27 mates and confirms each of 524,335 steps back by the engine's own moves, reaching 21,959 board states with White to move and 25,260 with Black to move, the longest 31 and 32 plies. The check walks every move of both sides to the window, deepening from 1, and certified 189, 776, 1,260, 1,498 and 2,105 board states at windows 2, 4, 6, 8 and 10: exactly those whose working distance is within the window, with that distance and a first move one layer nearer, none missed or wrong. One that needs more plies than the window stays uncertain and is not counted wrong [C22]. With the placeholder catalog the answers were the same as with none, and window 6 took 0.3 s instead of 352 s. A sample of records and of the checks that began them was run again from their inputs and reproduced. The window is a setting (`STAGE_B_WINDOWS`); the run with no catalog is capped at 4 because it grows about thirteen times for each two plies. The output on the designer's machine and in the session was identical apart from time. His run found no table files, so the working distances were compared with Syzygy in the session, and again with the designer's own KRvK files. `check_b.py`, which shares no code with the goal files and takes distances from the tables, agreed on the layers, totals and certified counts for both outputs. Of six deliberately broken copies four failed, and two (a failed record answering one ply too widely, an exact record answering beyond the plies left) gave the same results, which is not a proof that they are harmless. Ledger [spec: survey 68]: the working distances are 283,314 bits (47,219 board states, 6 bits each), scaffolding of this boundary and not the approach's storage; the placeholder catalog, a record for every board state met, is 1,274,585 bits at the largest window, more than any other part of the example, which is a reason for C19 to stay open; the largest check tree held 11,342 board states, transient; the walk took 0.1 s. *Added 4 December 2026 [spec: survey 81]: the catalog in this stage serves part-wise certification, a different goal outside the survey, and is not carried into stage C. It was taken out of this stage's code on 4 December 2026 (revision 3 in `survey_stage_b.zip`): the check and its results at windows 2 and 4 are unchanged (189 and 776 certified on the rook, same node counts), the default windows are 2 and 4 because each check now stands alone, and windows 6 to 10 are out of reach at this size. The run time of a progression is not a concern of the survey, and the time that matters is t in play [spec: survey 81, 78].*

**Stage C, built, run and checked (5 December 2026).** `segment.h`, `priors.h`, `between.h`, `construct_truth.h`, `construct_depth.h`, `orient.h`, `measure.h`, `krvk_c.cpp` and `check_c.py`, with stage A and B files unchanged, a README, the output of the full sweep, a selection demonstration and the priors that demonstration saved, as `survey_stage_c.zip`. Everything particular to one segment sits behind `segment.h` [C42], including a hook for a derived condition for boundary board states (survey 79), built as a hook only because KRvK has none. Both modes run in one goal [C43]. KRvK with the rook is the example. The settings are read when the goal runs: the modes, the spacings, the windows, the tries and passes of phase 2, the allowance, the sample, a folder to save each point's priors in, and a target shape [C49, C50]. For each mode, spacing and window the goal reports the priors, the bits of an entry from the counts, the coverage, the priors judged against the working distances, the board states a play resolves, the changes phase 2 tried and kept, and a ledger that includes the machine (processor, threads, memory, load). The working distances, which agree with Syzygy, judge the result in both modes and build only the truth rooted one. The debug output of the first versions is taken out.
- *Result.* The sweep (modes truth and depth, spacings 1, 2, 3 and 5, windows 4, 6 and 8 for depth) is 16 points. It passes with no failures and agrees with Syzygy. At every point, before and after phase 2, all 47,219 won board states are covered, none resolves slower than the working distance, none faster (impossible), none is unresolved, and no prior has a wrong value or child. The depth built mode used no truth source in construction, at windows 4, 6 and 8.
- *Cost points (KRvK example), after phase 2 with no cap.* Bits of an entry 33 to 34 truth rooted and 36 to 38 depth built.

| Mode | Spacing | Window | Priors | Bits of entries | Nodes per play, average |
|---|---|---|---|---|---|
| Truth rooted | 1 | | 21,880 | 743,920 | 29 |
| Truth rooted | 2 | | 12,405 | 421,770 | 511 |
| Truth rooted | 3 | | 7,926 | 261,558 | 8,185 |
| Truth rooted | 5 | | 4,233 | 143,922 | 249,603 |
| Depth built | 1 | 4 | 12,308 | 455,396 | 502 |
| Depth built | 2 | 4 | 13,078 | 483,886 | 452 |
| Depth built | 3 and 5 | 4 | 13,249 | 490,213 | 437 |
| Depth built | 1, 2, 3, 5 | 6 | 8,440, 7,697, 8,434, 8,715 | 312,280, 277,092, 312,058, 322,455 | 7,461, 8,352, 7,813, 7,225 |
| Depth built | 1, 2, 3, 5 | 8 | 6,533, 4,762, 5,717, 6,246 | 248,254, 180,956, 217,246, 237,348 | 54,594, 68,419, 61,902, 59,441 |

The working distances are 283,314 bits, scaffolding of this segment and not the approach's storage. Several configurations now cost fewer bits than that table, the truth rooted spacings 3 and 5, the depth built window 6 at spacing 2 and window 8 at every spacing, and each pays for it in plays that resolve thousands to hundreds of thousands of board states. The window is a strong lever: window 8 gives 181,000 to 248,000 bits and 54,000 to 68,000 nodes per play, window 4 about 455,000 to 490,000 bits and 440 to 500. Phase 2 without the cap removes much more than with 3,000 tries (truth rooted spacing 2: 491,946 to 421,770 bits; depth built window 4 spacing 1: 772,274 to 455,396). With a target of at most 300,000 bits and 1,000 nodes per play on average no point fit, and the three closest were presented; with a target of 330,000 bits and 10,000 nodes per play, three of four points fit (truth spacing 3, depth window 6 at spacings 2 and 3). One segment does not show how any of this scales.
- *What the first versions showed.* Spacing alone left board states unresolved or slower, which is what survey 76 and 83 say. The first depth built version placed spaced priors over all layers at once and found priors only where the tree already resolved a line, and at window 4 and spacing 2 it left 36,822 board states unresolved and then 27,985 resolved slower than the working distance, none of which the window could see. Making the entries true again exposed that an entry is a claim (C48). Placing the priors that must exist, lowest layer of hidden routes first, removed all of it [spec: survey 86].
- *The check.* `check_c.py` shares no code with the goal files. It reads the saved priors as board states and takes every distance from the Syzygy files through python-chess. For each file it checks that every prior is a won board state with White to move, that the header's count is the file's, that a condition child is a checkmate and a prior child is in the file, that the chain of distances to a condition is the Syzygy distance, that the child is reached on a line of best play in the plies stored, that the bits of an entry and of the file worked out again from the counts equal the goal's lines, that a pruned proof tree written in the check resolves a sample of won board states to the Syzygy distance, and that the goal printed PASS with no slower, unresolved or impossible. It passed on the 32 files of the sweep and the 8 of the demonstration. Four deliberately broken copies (a distance changed, a printed bit count changed, the PASS replaced, a prior line removed) each failed.
- *A finding in the depth built mode, judged no issue by the designer (item 24, 5 December 2026).* The chain value of every prior equals the Syzygy distance, and the child of every prior sits at the Syzygy distance less the plies stored, so no entry resolves slower than the truth. In some entries the child named is not on a line of best play from its prior in the sense that each move of the line takes one ply off the distance: of 1,920 entries sampled across the 32 files, 34 depth built ones and no truth rooted one. The line is the one the window's table finds. The check allowed every equally optimal move and reply, so a choice among tied optimal moves is not what produces these. In the cases examined, a line needs at least one move of the side holding the priors that does not take a ply off the distance and at least one reply that is not the best, and the two offset, so the child is reached in the same plies at the same distance. The designer's judgement is that this is expected, since the child chosen is equally optimal in plies to the mate, and that Syzygy stores one move of several that are optimal. The choice of line among equals follows the engine's move order (C31) and is variable. The build is unchanged.
- *Not built:* loading a prior into a survey (survey 59, left open), moving and replacing for cost (built only if a configuration showed removal leaving cost behind, and none did here), a derived condition beyond its hook. KRvKR was run afterwards as a second segment (C52). A save folder must exist before the goal is run; the goal reports `save failed` where it does not.

**The stages composed (5 December 2026) [C51].** `krvk_survey.cpp` runs stage A, then stage B, then stage C, once each, in one goal. The three stage files are included as they stand, each in a namespace of its own with its own goal entry switched off, so no stage's code was changed (checked: byte for byte the same as the delivered stages). `check_survey.py` runs the three independent checks (`check.py`, `check_b.py`, `check_c.py`) on the one output and requires the goal's own `result PASS` of each stage. In the session the composed goal took 3.5 minutes at the defaults, printed PASS for each stage (stage A: 59,136 numbers, 27 conditions; stage B: 21,959 White-to-move board states reached, agreement with Syzygy; stage C: 16 saved files, all 47,219 won board states covered, none slower, unresolved or impossible), and `check_survey.py` passed. The package builds and runs from a clean unpack. It is packaged as `survey_composed.zip` with a README, the stage C README and the composed run's output.

*What the composition is not.* Stage B's certification check runs as it stands, with no priors, and stage C does not call it: stage C builds and judges its priors with its own code, against the working distances and Syzygy. So the priors are not certified by stage B's check, and no stage is run again with what another produced. The designer chose this on 5 December 2026, reasoning that stage C's back-to-front construction, each iteration covering its whole iteration space, may already do what a further loop of the check against the priors would do, and that nothing so far shows that loop to be required; it would be considered if another segment shows it to be (item 25). On KRvK, the priors agree with Syzygy at every won board state, which is the judgement available here and not a proof for other segments.

**A second segment, KRvKR, and the chaining of segments (5 December 2026) [C52].** The survey was applied to KRvKR in depth built mode with no KRvKR tablebase (`krvkr_survey.zip`), by a new `segment.h` and `krvkr_c.cpp` behind the seam of C42, with the workflow headers unchanged. What was found, and the points where the code chose because the survey had not decided, are in `boundary_board_states_f_p_survey_segment_chaining.md` (§2 for the run, §3 for the gap). The code's choices are dated placeholders awaiting the designer, and none is a decision: the priors held for White's wins with Black's as the colour mirror (valid where both sides have the same pieces, and appropriate by his statement 1 of the chaining file, to be stated when priors are presented); the conditions enumerated and not generated; an exit numbered by the downstream board state it enters; the value taken as the plies to the first exit; the downstream resolved from the priors built for it in the same process; and no phase 2, since the step back is not built for this segment. The run is the null metric case only (chaining file, statements 19 and 20). Compared on 5 December 2026 with the KRvKR Syzygy tables on every board state (the window 6 and spacing 2 file): no wrong resolution and no missed forced win, the unresolved board states being draws and the colour mirror (empirical record §4, reading 8 [now in the history file]). The designer judges that no second phase is needed for this segment, to be left unless another segment needs it. The designer states that the gap is the chaining of segmented dependency units, in which the generator produces the exits of a boundary (terminal, capture, metric), and that what the generator carries forward for each exit, where it is held and who does the work and when is an explicit open variable front of integrated specification, balanced under the cost model (chaining file, statements 8 to 31). It is the same kind of front as the configuration of stage C above: a choice among coverage, speed and storage whose configuration changes the frontier that can be reached. Nothing is built for the chaining and no stage is approved for it. The designer's scope for stage D, once approved, is stated in the chaining file (statement 32): the general agnostic approach applied to any boundary, with the metric conditions and the generator's open front chosen per boundary. As of 5 December 2026 the code does not explicitly consider hosting the generator or the information about exits off the storage window, and no example hosts anything off storage, since none of the code references and operates on off-host storage. That is the present state, to be revised when it is coded, and it leaves that front open. The program this serves is stated in goals general 33: a systematic test of compositions of integrated specifications, whose viability can depend on the machine through t, and not a claim that any composition will beat Syzygy.

**The first build of stage D: the capture exits of KRvKR as a stored list (5 December 2026) [C53].** Built at the designer's direction (chaining file, statements 39 and 40), as a script that produces the exits as destinations before the survey and a setting by which the survey fetches from the list. `exits_gen.cpp` (a goal that resolves KRvK once, works back from each KRvK board state with Black to move by the un-capture, confirms each with the engine's legal moves, and writes the list), `exits.h` (the file format, the writer, and a reader that searches by reads from the file), `KRVKR_EXITS` in `krvkr_c.cpp` (when set, the exits come from the list and the downstream is not built in the survey's process; when not set, nothing changes), and `check_exits.py` (the independent check, in python-chess). The choices are the session's or the designer's as stated, each replaceable and marked in the code as a variable front: how the list is produced does not matter (statement 39), so the un-capture is one process that gives the list and another can take its place; the record is the destination and a class, forced win or uncertain (statement 40); ties are not built; the list is a file on the machine's disk read part-wise, a stand-in for off-host storage; the downstream is resolved at a window and spacing of its own and these are kept in the file's header. Result (window 6, spacing 2): 28,055 destinations, 25,259 forced win and 2,796 uncertain; the survey with the list gave values and priors files byte for byte equal to the run without it; `check_exits.py` passed, and failed on a copy with a class changed and on a copy with a record dropped (empirical record §4, reading 9 [now in the history file]). The mates, the capture of the White rook and the metric exits are not generated as destinations, and the segment's loop still builds the move array.

**Generalization to other segments, to be considered [spec: survey 69].** The aim is that any irreversible segmented boundary can be given to the same workflow. Stages A and B demonstrate the specified process on KRvK, and the parts below are where KRvK's shape sits in the code. They are modular and replaceable. Several are in the workflow files and not only the boundary files, so those will change too. What separates a segment's parts from the workflow's was decided on 4 December 2026 as an implementation choice, replaceable [C42]: from stage C on, the survey code reaches the parts listed below only through named functions, each marked as particular to one segment. Moving to another segment replaces those functions and no workflow code.
- `boundary.h`: the board state as three squares and a side, the numbering by king pairs, the legality test, and folding by the eight board symmetries (which do not hold with pawns or castling).
- `conditions.h`, `krvk.h`: the generator's structure (netted king, other king, unit) and the nets.
- `walk.h`: the step back for exactly these three piece kinds, the board written out for the engine, no uncaptures, no irreversible exits.
- `certify.h`: the board state number from three pieces, the taken unit and the stalemate as draws, and one side only able to win.
- `krvk_b.cpp`: the KRvK constants and names.
- A fault in the stage B test logic, found by that run and corrected (revision 2, 2 December 2026): a drawn board state with White to move has no working distance and was read as within the window. KRvK has none, so its results stood. With a bishop it gave 24,178 missed and a failure; after the fix, 0 missed and a pass, identical on the designer's machine and in the session. The unit is now a setting. A boundary with both won and drawn White-to-move board states has not been run.
- Run with another unit, stage B gave the same agreement with Syzygy for KQvK (distances agreeing, none missed or wrong), and found no mates for KBvK and KNvK. This is a change of unit and not of the segment's shape.

Needed: the engine built with the final bridge patch and `goals=yes`, and `KRvK.rtbw` and `KRvK.rtbz` in one folder. The intended commands, to be confirmed when the files exist:

```
SF="$HOME/path/to/Stockfish"
TB="$HOME/path/to/tables"
cp -R goals/priors "$SF/src/goals/"
cd "$SF/src"
make goal GOAL=goals/priors/krvk.cpp goals=yes
make goal GOAL=goals/priors/krvk_use.cpp goals=yes
printf 'setoption name SyzygyPath value %s\nsetoption name GoalFile value goals/priors/krvk.so\nquit\n' "$TB" | caffeinate -i ./stockfish
# use, after progression has saved the priors
printf 'setoption name GoalFile value goals/priors/krvk_use.so\nquit\n' | caffeinate -i ./stockfish
```

A session can check building and logic with a made-up network. Move results mean something only on the designer's machine.

---

---

# From the survey segment chaining file: §2

## 2. What the run on a second segment showed

The session's, from the survey applied to KRvKR in depth built mode (`krvkr_survey.zip`, 5 December 2026), with no tablebase of KRvKR read. The example is KRvKR, and the points are stated for any segment with an exit into another segment.

- **The run is the null metric case only.** By statements 19 and 20 the KRvKR boundary of the run has no metric conditions (no castling rights considered), and the boundaries that differ from it only in M exist and were not built. The exits of the run are capture exits of the form (x,y,M) to (x,y',M) with M null, and the mates are the terminal exits; the metric exits and the combined exits of statements 17 and 18 did not arise.
- **The exits into the next segment dominate the conditions.** The segment has 603 mates and 25,259 exits into the downstream segment, 25,862 conditions in all. The conditions the survey generated for the first segment were the mates only (27 for KRvK), so the pool of conditions here is almost all exits.
- **An exit was a condition only where the downstream was resolved as won.** The capture of the rook enters a board state of the downstream segment (KRvK, Black to move). The run took which of those the downstream resolves as won from the priors the survey had built for the downstream, in the same process, and it counted the capture as an exit only for those. The downstream's value table was held in memory while the segment was built. The run decided this once and did not carry it into the entries.
- **The result of the run did not depend on how the downstream had been built,** within what was tried: the downstream built at a window of 4, 6 and 8 and a spacing of 1 and 2 gave the same exits and the same result.
- **The region the survey resolved ended at 7 plies,** the same for every window from 4 to 16, and the board states not resolved (70.9% of those with White to move) are left without a prior, as survey goal statement 71 describes. The survey cannot say from itself which of them are draws, losses or wins it did not certify. Compared afterwards with the KRvKR Syzygy tables (5 December 2026), they are draws and the colour mirror of White's wins: no resolved board state was wrong and no won board state was left unresolved (empirical record §4, reading 8 [now in the history file]).
- **The entry.** The child pointer of a prior is 15 bits because the pool of conditions is 25,862, and an entry is 43 to 46 bits. The cost of the exits is therefore carried in the width of every entry through the child pointer, and the number of exits grows it.
- **What was not tested.** What happens to the upstream priors when the downstream priors change, and any chain of more than two segments. The play of the code takes the exits as decided by the construction and does not reach into the downstream. The session had said, in the README of the run, that a play would have to reach into the downstream priors at a capture. That was wrong, by statement 15: the exits are decided by the construction and carried by the list of conditions that the generator produces, so play does not need the downstream.


### The first build of stage D, on the capture exits of KRvKR (5 December 2026)

The session's, offered for correction, from statements 39 and 40. The code is in `krvkr_survey.zip` (`exits_gen.cpp`, `exits.h`, the setting `KRVKR_EXITS` in `krvkr_c.cpp`, `check_exits.py`). The decisions below are choices of integrated specification, each replaceable, and each is marked in the code as a variable front.

- **What was made.** A generative script, `exits_gen.cpp`, resolves the downstream (KRvK) once, produces every capture exit of KRvKR as a destination, and writes a list: each destination's number in the downstream's numbering with a classification, sorted, five bytes a record. The survey fetches from the list part-wise (a binary search by reads from the file) and no longer works the exits out from the downstream's value table in its own process. Without the setting the survey is as it was.
- **How the list is produced, which statement 39 says does not matter.** The script works back from the downstream board states with Black to move: it puts a Black rook back on the square a White piece stands on and keeps the destination if a legal White move from a legal KRvKR board state, by the engine's move generator, captures there and enters it. It does not walk the board states of KRvKR. It found 28,055 destinations, of which 25,259 are classed forced win (the number of exits the enumeration finds) and 2,796 uncertain. The list is 140,307 bytes. The same bytes came from a second run, so it is reproducible. The work took 0.07 seconds after 0.45 seconds to resolve the downstream.
- **What is carried (statement 40).** The destination and a class: 1 forced win where the survey's resolution of the downstream (window 6, spacing 2) has it as won, 0 uncertain where it does not. The classes forced loss and draw of statement 14 are not produced, since the survey certifies no draw and no loss (survey 72). The two ways of settling a tie in statement 40 (read the downstream priors during the survey, or carry the plies to the forced win in the record) are not built, and the record would grow by the field. The metric of the segment does not use the downstream distance (§4), so the first build needs neither.
- **What it showed.** The survey run with the list built no downstream in its own process, and its saved values and priors files are byte for byte the files of the run without the list (window 6, spacing 2). Reading the list took 6,025,059 reads of the file, and the segment's setup took 8.9 seconds against 5.0 without the list. These are measured costs of a local file standing in for off-host storage, and are not judged.
- **How it was checked.** `check_exits.py`, which shares no code with the goal and uses python-chess, found every destination reached by a legal capture; for 300,000 random legal board states with White to move, found all 97,241 captures of the Black rook entering a destination in the list (none missing); and found all 25,259 forced win destinations lost for Black in the KRvK Syzygy table, the 2,796 uncertain being draws there. The check failed on a copy with one class changed, and on a copy with one record dropped.
- **What it does not do.** The mates (the terminal exits) are still found in the segment's own loop. The capture of the White rook, which enters KvKR (Black's win, and no condition of White's survey), is not listed. No metric exits arise (M is null). The segment's loop still goes through every board state to build the move array, which is the segment's working storage. Nothing is hosted off the machine: the list is a file on its disk. The generator is for one boundary, KRvKR, and the first point on its front for another boundary is chosen when that boundary is taken up (statement 32).

---

---

# From the survey agnostic operation file: §6 to §7

## 6. How it is tested

- **Independent checks.** Each check shares no code with the goal. `check.py` and `check_b.py` check stages A and B (numbering and conditions; the certification against Syzygy). `check_c.py` checks stage C's priors as board states against Syzygy: that each prior is a won board state, that the chain of distances is the Syzygy distance, that the child is reached on a line of best play, that the bits recomputed from the counts are the goal's, and that a pruned proof tree written in the check resolves a sample to the Syzygy distance. `check_survey.py` runs the three on the composed goal. `check_krvkr_self.py` checks the KRvKR result without any KRvKR table, and `check_krvkr_syzygy.py` compares it with the KRvKR tables on every board state. `check_exits.py` checks the stored list of KRvKR exits (soundness, completeness on a sample, the classes against the KRvK table).
- **Syzygy as a composition.** The survey operation is one composition and Syzygy is another [goals general 33]. The Syzygy result can be reproduced from the program by specifying the integrated specifications to match the approach that implements it, which shows whether that configuration is optimal [goals general 33]. At the other end of the spacing range the survey stores a prior for every resolved board state: with spacing 1, the KRvKR build held 392,459 priors, one for each resolved White-to-move board state (the session's observation from the sweep, not a statement of the designer's).
- **A sweep.** Settings are read at run time, a sweep over configurations reports each point, and a target given as constraints presents the closest configuration [plan C49, C50].
- **A result is read under its configuration.** The run says what it ran and which statements it follows before it is run, and a result under a configuration the designer did not choose is not offered as evidence for or against his approach [onboarding rule 13].
- **Failed attempts count.** If Syzygy remains best, the failed attempts are collected as load bearing evidence that the limitation Syzygy states is the real one, and why an attempt fails informs how the program proceeds. A composition that extends the frontier past those limits means the program has succeeded in one of its goals outright [goals general 33].

---

## 7. What has been shown so far

Stated as dated results, with where each is held, and not as claims about other segments.
- **KRvK** (stages A to C, composed, 5 December 2026). The priors agree with Syzygy at every won board state under every configuration of the sweep, with the three checks passing, in both modes [plan §6 [now in the records file]; record reading 7 [now in the history file]].
- **KRvKR, depth built, no KRvKR table read when it was built** (5 December 2026). Compared on every board state with the KRvKR tables: no wrong resolution, no missed forced win, and the unresolved board states are draws and the colour mirror of White's wins, which is the expected uncertainty. No phase 2 is needed for it [record reading 8 [now in the history file]; goals general 34].
- **KRvKR with its capture exits generated and stored before the survey, first build of stage D** (5 December 2026). The generator produced 28,055 destinations, 25,259 of them forced win, the number the enumeration finds. The survey fetching from the stored list, with no downstream built in its own process, gave values and priors files byte for byte equal to the run without it. The independent check of the list passed [chaining 39, 40 and §2 there].
- **Limits of these results.** One segment in the null metric case, with the mates still found by enumeration, the capture exits generated for this one boundary, the list a local file standing in for off-host storage, and the downstream distance and ties not carried. The designer states that the survey is not proven agnostic until the bridge between the generator and the agnostic approach is resolved [goals general 34; chaining 22 to 38]. [Later closure, 6 December 2026: survey chaining 41.]

---

---

# From the survey empirical record file: §2

## 2. What the code fixes

As of 30 November 2026. This is the survey code of 29 November, which measures the engine alone (survey goal file, statement 18). Each line is a choice of that code and can be programmed differently.

1. **Its parts.** A master goal file loads three replaceable parts: numbering and folding, a judge, and the survey. It runs through the bridge and uses two of its points: loading, which runs the survey, and the one where the engine's chosen move is handed to the goal.
2. **The boundaries it covers.** Boundaries with one piece besides the two kings, without pawns or castling rights, where only that piece's side can win.
3. **Numbering.** A number packs the side to move and the squares of the three pieces. It numbers any board state. It is not a place in a list of conditions (statement 5).
4. **Folding.** The representative of a fold class is the smallest number among eight symmetries. A move is brought back to the board as played by its two squares only.
5. **What is surveyed, and in what order.** Every number is gone through to find the representatives. Those surveyed are the ones the stronger side can win with that side to move, and those where the defending side can both hold the draw and give it up. They are ordered by distance to mate, nearest first.
6. **The judge.** Distances to mate are built back from the mates as working data and checked against Syzygy. The engine does not see them. They are not priors and not d, although the code names the variable that holds them `priors`.
7. **Each board state.** The count starts at zero, with no move history, search memory cleared, one thread and the engine's own use of tables off. The engine is asked in the representative's orientation. Its move is taken as it gives it. t is stood in for by a number of searched positions, a test value.
8. **The batch.** One line for each deviation, under a header that records the configuration.

---

---

# From the survey empirical record file: §3.1

### 3.1 Not in the code

1. Priors, and any entry.
2. A lookup of priors inside the engine's search.
3. A certification check, and d.
4. The child and the distance.
5. The list of conditions, the spigot function and its inverse.
6. A search bounded between a prior and its child.
7. Reuse of priors from one board state to the next (survey goal file, statements 21 and 26).
8. A survey applied agnostically of pieces (survey goal file, statement 25).
9. A calculation of the bit size of an entry, and a count of the conditions of a boundary.

A scratch demonstration, which is not program code, shows parts of items 1, 4 and 5 for the demonstration's boundary (§0).

The F/P code is recorded in `boundary_board_states_f_p_empirical_record.md`. Its one stored format for a prior holds d and an opaque index and no child (§2, item 4 there). A format used by the survey would be a new choice (statement 2).

---

# From the survey empirical record file: §5

## 5. Status

| Element | Status |
|---|---|
| Survey code | Written on 29 November 2026. Measures the engine alone. Builds no priors, certifies nothing, writes no d |
| Bridge | Held in the bridge file. Not changed for the survey |
| Priors, check, child and distance | The check is built (stage B). Priors, child and distance are built in stage C, in both modes, run on 4 December 2026 and finished on 5 December 2026 with an independent check, `check_c.py` (plan file §6). Shown earlier in part in a scratch demonstration (§0) |
| List of conditions, spigot and inverse | Requirements stated (survey goal file, statements 27 to 31, 35, 36 and 40 to 47; §1, statement 11). Composition open in general. Shown for the demonstration's boundary in a scratch demonstration (§0). Built as a demonstration in stage A and run on 2 December 2026 (plan file §6) |
| Bit size of an entry | Not calculated. How key and header are written is deliberately variable, and the calculation does not wait on it |
| Survey goal file | Statements 27 to 47 added on 30 November 2026, 48 and 49 later the same day, 50 to 66 on 1 December 2026, 67 to 69 on 2 December 2026, 70 to 87 on 4 December 2026, and 88 on 6 December 2026. Statements 37 and 39 moved to §1 here, as statements 11 and 12 |
| KRvK example | Built as a demonstration in stages A and B, run on 2 December 2026 (plan file §6). Shown earlier in part by a scratch demonstration (§0). Its generated outputs are to be stored and counted wholly in the storage window, denoted as a stand-in for storage outside it (§1, statement 10) |
| Search bounded between priors | Progression along the child is stated (§1, statement 17), and a first approach to the search (§1, statement 22). In the plan for the code, which is not approved for coding |
| KRvKR second segment | Built and run in depth built mode on 5 December 2026 (plan file C52) and compared on every board state with the KRvKR Syzygy tables: no wrong resolution, no missed forced win, the unresolved board states are draws and the colour mirror (§4, reading 8). No second phase needed for it, by the designer's judgement |
| Stage D, first build | The capture exits of KRvKR generated and stored before the survey, fetched by the survey part-wise from a file (plan file C53). The survey's values and priors are byte for byte those of the run without it, and the independent check of the list passed (§4, reading 9). The mates, the White rook's capture and the metric exits are not generated as destinations. Hosting is a local file |
| Plan for the code | Stages A and B approved, built and run on 2 December 2026. Stage C approved, built, run and checked, finished on 5 December 2026 (§4, reading 7; plan file §6). Stages A, B and C composed into one goal on the same day as a straight sequence, with stage B's check not applied to stage C's priors (plan file C51, item 25). Not built in it: loading a prior into a survey, moving and replacing for cost, a derived condition beyond its hook. The first build of stage D (the capture exits of KRvKR as a stored list) was directed by statements 39 and 40 of the chaining file and built and run on 5 December 2026 (plan file C53). The general generator of stage D is not built |
| General protocol | Compiled in §0 on 30 November 2026, in a shape the designer confirmed, offered for correction |
| Keep and remove | What informs it is stated (§1, statement 16). A first choice for the demonstration's boundary (§1, statement 14). How arrangements are searched is open |
| Certification by proof trees | Stated (§1, statement 15). How its part-wise composition extends is left open on purpose (§3.2), and it is outside the survey's scope. In the plan for the code, which is not approved. Not in program code, and not run |

---

---

# From the goal work file: §4 to §5

## 4. Attempts

None have been made. This section is begun when attempts begin. An attempt is written in four parts: what is given, with its sources in the construction file; the interactions between statements that are not stated, put as questions to the designer and not decided; the goal logic, with a tag on each part naming what it depends on; and what could not be derived. The goal is stated as a specification and not as a procedure, with the open pieces as named parameters, since the construction file leaves the approach to the goal open on purpose (item 40) and the working memory as a parameter (reading 63). Failed attempts are recorded here and not in the construction file. If a result bears on a statement in the construction file, the designer decides whether the statement is revised.

## 5. Status

| Element | Status |
|---|---|
| §1 | Copies of the construction file of 22 November 2026, unchanged |
| §2 | The designer's statements for the goal, 23 to 28 November 2026. No reading of them is made. Items 19 to 22 and 24 to 26 were moved to the survey goal file on 27 November 2026. Item 1 was reworded on 1 December 2026 |
| §3 | This file's readings, 25 November 2026. A collation of how the recorded statements connect as the flow of P, offered for correction. Its line on what is not specified was revised, and reading 2 added, on 27 November 2026. Reading 2, and the line on the evaluator in reading 1, were revised on 28 November 2026 for the bridge |
| §4 | No attempt made |
