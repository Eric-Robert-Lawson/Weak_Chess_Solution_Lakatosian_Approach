# Stockfish 19 implementation of the program

An executable implementation of the program applied to Stockfish 19 (tag `sf_19`, commit `edb0d9d`).

It has two layers. The **bridge** is the engine side: a patch that lets the engine load a goal file and ask it questions while it runs. It specifies no composition of integrated specifications and demands none. The **survey** is goal code that runs behind the bridge. It is one composition of integrated specifications: it forms priors for an irreversible segmented boundary, back to front. Syzygy is another composition, and others can be written as goal code behind the same bridge. The program's purpose is to survey the landscape of such compositions and compare them on the cost model (goals general 33). This file says what each layer is, how they fit, how to build and run the two survey examples, what the survey composition does, how compositions relate, and how to take up another boundary under the survey.

## 1. What is in this folder

| Folder | What it is |
|---|---|
| `bridge_stage_final/` | The engine side. `bridge_stage_final.patch` applies by itself to unchanged `sf_19`. Its `README.md` has the build steps and the sanity test. |
| `survey final/` | The goal side: `survey_composed.zip` (KRvK, stages A, B and C composed) and `krvkr_survey.zip` (KRvKR, a segment whose captures exit into KRvK). Each has its own `README.md` with the full commands, settings and checks. |

The earlier stage folders are history. Their patches are not applied on top of the final one.

## 2. How the layers fit

- The patch adds no F, no P, no loop and no priors. A goal file, written in C++, is loaded while the engine runs (the `GoalFile` setting), and the engine asks it at the points listed in `src/goal.h`. A goal file has the engine's full access. With no goal loaded, the engine behaves natively. A missing call point would take an engine rebuild.
- A goal is a **master goal file** that includes the pieces it uses and carries the one `STOCKFISH_GOAL` line. In the survey, `krvk_survey.cpp` is the master of the KRvK package and includes stages A, B and C as its pieces. `krvkr_c.cpp` is the master of the KRvKR package and includes `segment.h`, the segment behind the seam, together with stage C's workflow files.
- The survey uses the engine as its move generator and, for KRvK, its Syzygy probing code (stage B's walk). The KRvKR build reads no table: Syzygy files are used only by the checks that judge it. The priors are not used inside the engine's search. Play follows them with a pruned proof tree between a board state and its child, made with the move generator only.

## 3. Build and run

**Engine, once.** From the Stockfish folder (details and the sanity test in the bridge's README):

```
git apply <path>/bridge_stage_final.patch
cd src
make objclean
make -j 4 build goals=yes
```

Goal files are built again after every engine rebuild. `ARCH` for a goal must be the one the engine was built with.

**KRvK composed.** Needs `KRvK.rtbw` and `KRvK.rtbz` in one folder, and `pip3 install chess` for the checks.

```
SF="$HOME/path/to/Stockfish"
cp -R goals/priors "$SF/src/goals/"
cd "$SF/src"
make goal GOAL=goals/priors/krvk_survey.cpp goals=yes ARCH=x86-64
mkdir -p survey_saved
printf 'setoption name SyzygyPath value /path/to/syzygy/folder\nsetoption name GoalFile value goals/priors/krvk_survey.so\nquit\n' \
  | STAGE_C_SAVE=survey_saved ./stockfish 2>&1 | tee survey_output.txt
python3 check_survey.py survey_output.txt /path/to/syzygy/folder survey_saved
```

It runs stage A, then B, then C, once each, and ends with one `result` line per stage and `check_survey.py PASS` or `FAIL`. (About 3.5 minutes for the run and about 2.5 for the check on the machine of the session.)

**KRvKR.** The KRvKR build needs no table:

```
cp -R goals/priors goals/krvkr "$SF/src/goals/"
cd "$SF/src"
make goal GOAL=goals/krvkr/krvkr_c.cpp goals=yes ARCH=x86-64
mkdir -p krvkr_saved
printf 'setoption name GoalFile value goals/krvkr/krvkr_c.so\nquit\n' | KRVKR_SAVE=krvkr_saved ./stockfish
```

**KRvKR with its capture exits generated first (stage D, first build).** A script produces the exits as a list before the survey, and the survey fetches from the list part-wise in place of working them out. Neither needs a table; the check does (the KRvK files):

```
make goal GOAL=goals/krvkr/exits_gen.cpp goals=yes ARCH=x86-64
mkdir -p exits_saved
printf 'setoption name GoalFile value goals/krvkr/exits_gen.so\nquit\n' | KRVKR_EXITS_OUT=exits_saved ./stockfish
printf 'setoption name GoalFile value goals/krvkr/krvkr_c.so\nquit\n' | KRVKR_EXITS=exits_saved/krvkr_exits_dw6_ds2.bin KRVKR_SAVE=krvkr_saved ./stockfish
python3 check_exits.py exits_saved/krvkr_exits_dw6_ds2.bin /path/to/KRvK/syzygy/folder
```

To compare it with Syzygy, put `KRvKR.rtbw`, `KRvKR.rtbz` and the KRvK files in one folder and run `check_krvkr_syzygy.py krvkr_saved/krvkr_values_w6_s2.bin <that folder>`. `check_krvkr_self.py` checks it with no KRvKR table. Settings are environment variables, and each package's README lists them.

## 4. The survey composition: what it does

The survey is one composition of integrated specifications. Its choices are integrated specifications of this composition and requirements of it alone: irreversible segmented boundaries, each kxvky with its own metric conditions M (castling rights, en passant, pawn placement, or null); exits of three classes; priors built back to front, each with a key, a child, a distance and d; certification by a pruned proof tree. By goals general 14 and 15, choosing an integrated specification excludes other viable approaches from what is being built while leaving them not ruled out, a requirement belongs to the choice that brings it, and the lowest level demands none of it. A different composition chooses differently. Tables by piece combination serving exhaustive coverage with no d-depth limit (goals general 16) is one such choice, and the program can emerge the results of Syzygy by choosing integrated specifications to match (goals general 15). So nothing in this section is the scope of the program.

Applied to any irreversible segmented boundary, with its M left open to what that boundary defines, the survey composition's procedure is:

1. **The boundary has three classes of exit**: terminal (a game ending board state inside the boundary), capture, and metric (a change of M in the same piece combination). The generator's goal is exhaustive coverage of them, and each exit is identified by the destination the generator produces.
2. **Order is back to front**, across boundaries as well as within one: a boundary is resolved after the neighbours its exits enter. A boundary with only terminal exits needs nothing downstream.
3. **Within the boundary**, priors are built back from the conditions, each with its key, its child, the distance to the child, and d, the depth to which the choice is certified (none when rooted in truth). Optimality is certified by a pruned proof tree to d. A board state that cannot be certified within the window is at the frontier of certainty, and gets no prior.
4. **Use**: play follows the priors; nothing of the downstream is loaded in play.
5. **Measure and compare**: a run reports bits, difficulty of a play, coverage and time, and a configuration is compared with others on the cost model, not confirmed best absolutely.
6. A downstream change is needed only if the soundness of the survey is compromised.

The full statement of this composition, with where each line comes from, is `boundary_board_states_f_p_survey_agnostic_operation.md` in the program's documents. This README does not replace it. Where they differ, that document holds. 'Agnostic' there means across boundaries and their metric conditions, within the survey composition (chaining statements 24 and 32). It does not mean that this composition is the only one.

## 5. Compositions

An **integrated specification** is a choice that excludes other viable approaches from what is being built, while progress is made on the choice and the others are not ruled out. The variable options are recorded, not as an exhaustive list and without making any one a requirement, and the choice among them rests on the balance of storage, speed and coverage (goals general 14). Integrated specifications are chained, each resolved up to a point as its own modular segment of goal code (goals general 13). A **composition** is a set of integrated specifications chained together, and the cost model determines the frontier of certainty a composition can reach under the storage limitation. The machine is part of it, since speed depends on t.

- **The survey is one composition, and Syzygy is another.** Syzygy is a single composition with given integrated specifications. The survey provides variance in the configuration of the priors, to see whether the frontier can change when the integrated specifications are optimized, and the program can emerge Syzygy's results by choosing integrated specifications to match (goals general 15 and 33). The two are compared on the cost model. No composition is a pass or a failure. If Syzygy remains best, the failed attempts are evidence for the limitation Syzygy states, and the work moves to other boundaries or other compositions.
- **The survey's variable fronts.** The survey composition keeps twenty fronts open and marks them in its code (the boundary and its M, the generator and its coverage, how an exit is identified, what is carried for an exit, how the downstream is read, where things are held, the mode of construction, the window, the spacing, d, the key and header, the metric of a value, which side's priors are held, folding, the certification check, orientation, selection, the machine, the storage outside the window, the search between priors). They are the fronts of this composition. The list is not exhaustive and makes none a requirement of the program, and a composition that is not the survey need not have them. Every specification the survey code fixes to run its example is marked in a comment headed `VARIABLE FRONTS FIXED IN THIS FILE`, with the row number of the front. `grep -n "VARIABLE FRONT" goals/priors/* goals/krvkr/*` lists them. The code is the bare bones framework that shows what zero integrated specifications looks like, so changing a fixed specification is part of the program's variance, and the code you read is one composition and not the approach.
- **The open front is in one place in the KRvKR example.** What the generator carries for an exit, how the downstream is read, and who does the work when, is `exitOf` in `krvkr_c.cpp`. It is left open on purpose, and the KRvKR README has the guide to programming it from this basis. Two points on it are built, chosen by `KRVKR_EXITS`: the downstream's value table in memory (the default), and a list produced before the survey by `exits_gen.cpp`, stored as a file and fetched part-wise (a stand-in for off-host storage), whose record for each exit is the destination and a class, forced win or uncertain. How the list is produced does not matter, so long as it is valid and can be stored and fetched; the process used works back from the downstream's board states. If the full list could not be held off-host, producing particular board states would become the thing to optimise, which is not built. How a tie is settled (read the downstream priors, or carry the plies to the forced win in the record) is also open.
- **Another composition is new goal code behind the same bridge.** The bridge is not changed for it, unless a call point is missing. It chooses its own integrated specifications, which may share none of the survey's: it need not use boundaries with M, the three classes of exit, back to front construction, a child or d. It is recorded as a variable option, measured on the cost model, and compared with the survey's and Syzygy's. Reproducing Syzygy's results, whether by setting the survey's fronts to match or as goal code of its own, is a choice among compositions and is not made here.

**To take up another boundary under the survey composition** (these steps belong to the survey's choices and do not apply to a composition that does not choose them):

1. State the boundary, its piece combination and M, and say whether M is null.
2. Define a generator that produces every terminal, capture and metric exit as a destination for that M, and number them as conditions.
3. Resolve the order: list the neighbours the exits enter. Their priors must exist first, from the survey or from a reference such as Syzygy.
4. Choose a point on every front, and mark each choice in the code as a variable front.
5. Run the survey back to front, and record the settings, the machine and the configuration with the result.
6. Measure, and compare with other configurations and, where a table exists, with Syzygy.
7. Change one front and run again, to see how the frontier moves. A result holds for the configuration it was obtained under.

## 6. What has been shown, and what is not built

Dated results, each for its configuration (5 December 2026):

- **KRvK, composed.** The priors agree with Syzygy at every won board state under every configuration of the sweep, with the three stage checks and `check_survey.py` passing.
- **KRvKR, depth built, no KRvKR table read when it was built.** Compared on every board state with the KRvKR tables (window 6, spacing 2): no wrong resolution and no missed forced win. The unresolved board states are draws and the colour mirror of White's wins. No second phase was needed for this segment.
- **KRvKR with the capture exits generated and stored before the survey (first build of stage D).** 28,055 destinations, 25,259 of them forced win, the number the enumeration finds. The survey fetching from the list gave values and priors files byte for byte equal to the run without it. `check_exits.py` passed, and fails on a changed class or a dropped record.

Not built, or left open on purpose:

- The general generator of stage D. The first build produces the capture exits of KRvKR as a stored list. The mates, the capture of the White rook and the metric exits are not generated as destinations, and the segment's loop still goes through every board state to build the move array. No generator exists yet for another boundary.
- Hosting off the machine. Everything runs in one process, except that the stored list of KRvKR exits is a file on the machine's own disk, standing in for off-host storage.
- Metric conditions and pawns, which neither example has (both have M null).
- Chains of more than two segments in code, and phase 2 for KRvKR.
- Use of the priors inside the engine's search, and the step 6 and stage D matters (use cost against progression cost, the test on the hosting machine).

The survey composition is not yet shown agnostic across boundaries: that waits on the generator bridging to the general approach (goals general 34). [Closed by the designer, 6 December 2026: survey chaining statement 41.]

## 7. The program's documents

They are kept with the program, not in this folder:

| File | Holds |
|---|---|
| `onboarding_protocol.md` | How a session works with the designer, and a description of each file |
| `boundary_board_states_f_p_goals_general.md` | Statements about goals in general, including the program's purpose and the first blind test |
| `boundary_board_states_f_p_survey_goal.md` | The designer's statements on the survey |
| `boundary_board_states_f_p_survey_agnostic_operation.md` | The survey composition applied to any irreversible segmented boundary, with its twenty fronts |
| `boundary_board_states_f_p_survey_segment_chaining.md` | Chaining of segmented dependency units, exit classes, metric conditions |
| `boundary_board_states_f_p_survey_implementation.md` | The plan for the code, its choices and what is built |
| `boundary_board_states_f_p_survey_empirical_record.md` | What was run and read |
| `boundary_board_states_f_p_stockfish_bridge.md` | The Stockfish bridge |
| `boundary_board_states_cost_model.md` | The cost model |
