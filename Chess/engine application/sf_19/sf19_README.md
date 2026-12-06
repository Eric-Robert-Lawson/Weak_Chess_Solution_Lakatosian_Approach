# Stockfish 19 implementation of the program

An executable implementation of the program applied to Stockfish 19 (tag `sf_19`, commit `edb0d9d`).

It has two layers. The **bridge** is the engine side: a patch that lets the engine load a goal file and ask it questions while it runs. The **survey** is goal code that runs behind the bridge: it forms priors for an irreversible segmented boundary, back to front, and can be compared with Syzygy where a table exists. This file says what each layer is, how they fit, how to build and run the two examples, and how to take up another boundary or another composition of integrated specifications.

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

To compare it with Syzygy, put `KRvKR.rtbw`, `KRvKR.rtbz` and the KRvK files in one folder and run `check_krvkr_syzygy.py krvkr_saved/krvkr_values_w6_s2.bin <that folder>`. `check_krvkr_self.py` checks it with no KRvKR table. Settings are environment variables, and each package's README lists them.

## 4. What the survey does, in the general case

The survey is an operation of F over an irreversible segmented boundary. A boundary is kxvky together with its own metric conditions M (castling rights, en passant, pawn placement, or null). The procedure, in the general case, is:

1. **The boundary has three classes of exit**: terminal (a game ending board state inside the boundary), capture, and metric (a change of M in the same piece combination). The generator's goal is exhaustive coverage of them, and each exit is identified by the destination the generator produces.
2. **Order is back to front**, across boundaries as well as within one: a boundary is resolved after the neighbours its exits enter. A boundary with only terminal exits needs nothing downstream.
3. **Within the boundary**, priors are built back from the conditions, each with its key, its child, the distance to the child, and d, the depth to which the choice is certified (none when rooted in truth). Optimality is certified by a pruned proof tree to d. A board state that cannot be certified within the window is at the frontier of certainty, and gets no prior.
4. **Use**: play follows the priors; nothing of the downstream is loaded in play.
5. **Measure and compare**: a run reports bits, difficulty of a play, coverage and time, and a configuration is compared with others on the cost model, not confirmed best absolutely.
6. A downstream change is needed only if the soundness of the survey is compromised.

The full statement, with where each line comes from, is `boundary_board_states_f_p_survey_agnostic_operation.md` in the program's documents. This README does not replace it. Where they differ, that document holds.

## 5. A composition, and other compositions

An integrated specification is one choice on one of twenty variable fronts (the boundary and its M, the generator and its coverage, how an exit is identified, what is carried for an exit, how the downstream is read, where things are held, the mode of construction, the window, the spacing, d, the key and header, the metric of a value, which side's priors are held, folding, the certification check, orientation, selection, the machine, the storage outside the window, the search between priors). A **composition** is the set of choices made together, and the composition decides what frontier can be reached. The machine is part of it, since speed depends on t.

- **The two packages are two compositions, not the approach.** The code is the bare bones framework that shows what zero integrated specifications looks like. Every specification the code fixes to run its example is marked in a comment headed `VARIABLE FRONTS FIXED IN THIS FILE`, with the row number of the front. `grep -n "VARIABLE FRONT" goals/priors/* goals/krvkr/*` lists them. Changing a fixed specification is part of the program's variance.
- **The open front is in one place in the KRvKR example.** What the generator carries for an exit, how the downstream is read, and who does the work when, is `exitOf` in `krvkr_c.cpp`. It is left open on purpose, and the KRvKR README has the guide to programming it from this basis.
- **Another composition is new goal code behind the same bridge.** The bridge is not changed for it, unless a call point is missing. Syzygy is a single composition with its own integrated specifications; the program's statement is that it can be reproduced by specifying the integrated specifications to match, and that the survey varies them to see whether the frontier moves. No composition is a pass or a failure. If Syzygy remains best for a boundary, the attempts are evidence, and the work moves to the next boundary or to other compositions.

**To take up a boundary or another composition:**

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

Not built, or left open on purpose:

- Stage D, the general generator that produces the exits as destinations in place of the enumeration, as code. The KRvKR conditions are found by going through every board state.
- Hosting off the window. Everything runs in memory in one process.
- Metric conditions and pawns, which neither example has (both have M null).
- Chains of more than two segments in code, and phase 2 for KRvKR.
- Use of the priors inside the engine's search, and the step 6 and stage D matters (use cost against progression cost, the test on the hosting machine).

The survey is not yet shown agnostic: that waits on the generator bridging to the general approach.

## 7. The program's documents

They are kept with the program, not in this folder:

| File | Holds |
|---|---|
| `onboarding_protocol.md` | How a session works with the designer, and a description of each file |
| `boundary_board_states_f_p_goals_general.md` | Statements about goals in general, including the program's purpose and the first blind test |
| `boundary_board_states_f_p_survey_goal.md` | The designer's statements on the survey |
| `boundary_board_states_f_p_survey_agnostic_operation.md` | The survey operation in the general agnostic case, with the twenty fronts |
| `boundary_board_states_f_p_survey_segment_chaining.md` | Chaining of segmented dependency units, exit classes, metric conditions |
| `boundary_board_states_f_p_survey_implementation.md` | The plan for the code, its choices and what is built |
| `boundary_board_states_f_p_survey_empirical_record.md` | What was run and read |
| `boundary_board_states_f_p_stockfish_bridge.md` | The Stockfish bridge |
| `boundary_board_states_cost_model.md` | The cost model |
