# Goal Documents: Index and Reading Order

> Session proposal of 5 December 2026, for the designer's review. Nothing in the goal documents has been reworded: text was moved between files, two blocks of copied text were removed after checking them against their originals, 18 bracketed pointers of the form [now in the X file] were added after citations whose target moved, and every statement and section keeps its original number. This index says where everything is. The designer decides whether any placement or removal stands.

The other documents (cost model, onboarding protocol, the F/P architecture files, the foundations, the d-depth and engine line, and the ideas to return to) are in the folders described in `00_documentation_map.md`.

## 1. What these documents are for

The program surveys the landscape of compositions of integrated specifications, to extend the frontier of certainty for the weak solution of chess under the cost model (goals general 33, 35). The documents are meant to make this easy to understand (goals general 33). The survey operation is one composition of integrated specifications, and the Syzygy approach is another (goals general 35).  The scope paragraph that the survey files carry, quoted from the plan:

> **Scope: the survey is one composition.** (Added 5 December 2026, the session's wording, from goals general statements 14, 15, 33 and 35.) This file concerns the survey, which is one composition of integrated specifications. Where it says 'the approach', 'general', 'agnostic' or 'required', it means within the survey composition, and 'agnostic' of the survey is the designer's word for its applying across boundaries and their metric conditions. The survey's choices (a boundary with its metric conditions M, exits of three classes, priors with a child and d, construction back to front) are requirements of the survey composition alone. Syzygy is another composition, and the lowest level of the program demands none of the survey's choices.

A reader or a new session should meet goals general 14, 15, 33, 35 and 36 before the survey statements, since the survey statements are read within them.

## 2. Reading order

**Tier 1, understanding (read in full first).** This index; goals general (statements 14, 15, 33, 35 and 36 first); the agnostic operation file §1 to §5.

**Tier 2, the survey and its plan (read in full for survey or code work).** The survey goal file; the plan (§0 to §5).

**Tier 3, read in full when a question touches it.** The chaining file; the empirical record; goal work; the choices register (a choice C is touched); the open fronts file (before proposing anything, to see what is held open on purpose); the records, history and provenance files.

Sizes now, in bytes. The reading order is a proposal, and the onboarding protocol of 6 December 2026 follows it.

| Tier | File | Bytes |
|---|---|---|
| 1 | `boundary_board_states_f_p_goals_general.md` | 44,206 |
| 1 | `boundary_board_states_f_p_survey_agnostic_operation.md` | 21,008 |
| 2 | `boundary_board_states_f_p_survey_goal.md` | 95,434 |
| 2 | `boundary_board_states_f_p_survey_implementation.md` | 59,420 |
| 3 | `boundary_board_states_f_p_survey_segment_chaining.md` | 58,139 |
| 3 | `boundary_board_states_f_p_survey_empirical_record.md` | 37,602 |
| 3 | `boundary_board_states_f_p_goal_work.md` | 24,258 |
| 3 | `boundary_board_states_f_p_survey_implementation_choices.md` | 20,973 |
| 3 | `boundary_board_states_f_p_goal_docs_open_fronts.md` | 28,681 |
| 3 | `boundary_board_states_f_p_goal_docs_records.md` | 42,680 |
| 3 | `boundary_board_states_f_p_goal_docs_history.md` | 18,419 |
| 3 | `boundary_board_states_f_p_goal_docs_provenance.md` | 8,921 |

## 3. The files

Scope is what the text is about; standing is what the text is now (the session's classification, for correction).

| File | Scope | Standing | What it holds |
|---|---|---|---|
| `boundary_board_states_f_p_goals_general.md` | general | current | The designer's statements on goals in general: integrated specification (14, 15), composition (33, 35), non-viable approaches as progress (36), the aim as a weak solution beside the strong one (37), success as moving the frontier (38), progress on composition as part of the innovation (39), new to the field as far as can be told (40), what is claimed as new being the composition (41), measuring compositions against the cost model (42), the frontier of certainty and the cost model. The spine of understanding. |
| `boundary_board_states_f_p_survey_agnostic_operation.md` | survey composition | current | The survey operation as one composition of integrated specifications, applied across boundaries: principle, procedure, what chaining adds, the integrated specifications and their variable fronts (§4), applying it step by step, and where each thing is held (§9). |
| `boundary_board_states_f_p_survey_goal.md` | survey composition | current | The designer's statements on the survey, 2 to 92 in the order made (statement 1 is in the history file), the statements it rests on elsewhere (§2), and the statements ported from the retired exact check goal file (§5, as EC). |
| `boundary_board_states_f_p_survey_implementation.md` | code | current | The plan for the code: what gets written, engine behaviour relied on, what a prior holds, the six steps, the certification protocol, priors in two phases, runs and settings (§0 to §5). |
| `boundary_board_states_f_p_survey_segment_chaining.md` | survey composition | current | Chaining segmented dependency units: the designer's statements 1 to 51, the gap stated precisely (§3) and the variable fronts listed and not chosen (§4). |
| `boundary_board_states_f_p_survey_empirical_record.md` | survey composition | current and historical | The general protocol beside the demonstration's boundary (§0) and the designer's statements on constructing the survey, 1 to 30 (§1). Several are earlier wording of statements now in the survey goal file. §7 records the size of the survey's and the reference's stores per board state, §8 a calculation of writing the child as a choice among those within reach, §9 the routes measured, with keys as gaps applied, and §10 answers held as differences with the fold inside a mirrored boundary (7 December 2026). |
| `boundary_board_states_f_p_goal_work.md` | general | current | The designer's statements for the goal approach, 1 to 28 (§2), stated in general terms; the construction file is the base. |
| `boundary_board_states_f_p_survey_implementation_choices.md` | code | current and historical | Plan §7: the session's choices C1 to C53 with their decisions, replacements and removals. |
| `boundary_board_states_f_p_goal_docs_open_fronts.md` | all | open | Open fronts of every file in one place (goals general §2, agnostic §8, chaining §5, record §3.2, survey goal §3, plan §8), and what is set aside deliberately (plan §9). |
| `boundary_board_states_f_p_goal_docs_records.md` | survey composition and code | historical record | Plan §6 stages and commands, the second-segment run, how it is tested and what has been shown, what the 29 November code fixed, status tables, goal work attempts. |
| `boundary_board_states_f_p_goal_docs_history.md` | survey composition and general | historical | Survey statement 1 (revised by 77) and the session's readings of goal work §3 and record §4. |
| `boundary_board_states_f_p_goal_docs_provenance.md` | all | reference | The provenance sections of the survey goal, record, chaining, plan and agnostic files. |

## 4. Where each original section went

Section numbers were not changed. A citation of the form "file §N" resolves by this table.

| Original file | Section | Now in |
|---|---|---|
| goals general | §1 The designer's statements | (same file) |
| goals general | §2 What is open | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey agnostic operation | §1 The principle | (same file) |
| survey agnostic operation | §2 The procedure of the survey composition, applied to any boun | (same file) |
| survey agnostic operation | §3 What the chaining adds | (same file) |
| survey agnostic operation | §4 The integrated specifications | (same file) |
| survey agnostic operation | §5 Applying the survey composition to a boundary, step by step | (same file) |
| survey agnostic operation | §6 How it is tested | `boundary_board_states_f_p_goal_docs_records.md` |
| survey agnostic operation | §7 What has been shown so far | `boundary_board_states_f_p_goal_docs_records.md` |
| survey agnostic operation | §8 Open, and left open on purpose | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey agnostic operation | §9 Where each thing is held | (same file) |
| survey agnostic operation | §10 Provenance | `boundary_board_states_f_p_goal_docs_provenance.md` |
| survey goal | §1 The designer's statements | (same file) |
| survey goal | §2 Statements it rests on, held elsewhere | (same file) |
| survey goal | §3 What is open | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey goal | §4 Provenance | `boundary_board_states_f_p_goal_docs_provenance.md` |
| survey goal | §5 Statements ported from the retired exact check goal file | (same file) |
| survey implementation (the plan) | §0 How this file is used | (same file) |
| survey implementation (the plan) | §1 What gets written | (same file) |
| survey implementation (the plan) | §2 Engine behaviour the plan relies on | (same file) |
| survey implementation (the plan) | §3 What a prior holds | (same file) |
| survey implementation (the plan) | §4 The six steps | (same file) |
| survey implementation (the plan) | §5 Runs, settings and report | (same file) |
| survey implementation (the plan) | §6 Stages, and what the designer runs | `boundary_board_states_f_p_goal_docs_records.md` |
| survey implementation (the plan) | §7 Choices awaiting the designer | `boundary_board_states_f_p_survey_implementation_choices.md` |
| survey implementation (the plan) | §8 Open, and left open on purpose | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey implementation (the plan) | §9 Outside the survey, kept for later goals | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey implementation (the plan) | §10 Provenance | `boundary_board_states_f_p_goal_docs_provenance.md` |
| survey segment chaining | §1 The designer's statements | (same file) |
| survey segment chaining | §2 What the run on a second segment showed | `boundary_board_states_f_p_goal_docs_records.md` |
| survey segment chaining | §3 The gap, stated precisely | (same file) |
| survey segment chaining | §4 The variable fronts, listed and not chosen | (same file) |
| survey segment chaining | §5 Open, for the designer | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey segment chaining | §6 Provenance | `boundary_board_states_f_p_goal_docs_provenance.md` |
| survey empirical record | §0 The general protocol beside the demonstration's boundary | (same file) |
| survey empirical record | §1 The designer's statements (30 November and 1 December 2026) | (same file) |
| survey empirical record | §2 What the code fixes | `boundary_board_states_f_p_goal_docs_records.md` |
| survey empirical record | §3 What is not in the code, and what is to be resolved | `boundary_board_states_f_p_goal_docs_open_fronts.md` |
| survey empirical record | §3.1 Not in the code | `boundary_board_states_f_p_goal_docs_records.md` |
| survey empirical record | §4 Readings | `boundary_board_states_f_p_goal_docs_history.md` |
| survey empirical record | §5 Status | `boundary_board_states_f_p_goal_docs_records.md` |
| survey empirical record | §6 Provenance | `boundary_board_states_f_p_goal_docs_provenance.md` |
| goal work | §1 Carried forward from the construction file, with 1.1 to 1.5 | removed, see §6 |
| goal work | §2 The designer's statements for the goal | (same file) |
| goal work | §3 This file's readings | `boundary_board_states_f_p_goal_docs_history.md` |
| goal work | §4 Attempts | `boundary_board_states_f_p_goal_docs_records.md` |
| goal work | §5 Status | `boundary_board_states_f_p_goal_docs_records.md` |

## 5. Numbering notes, replacing the stub entries

These entries held numbers, and their text was only a pointer. The numbers are kept here so that no citation of them is left unexplained. The text of each stub is quoted as it was.

| Number | Stub text as it was |
|---|---|
| goals general 22 | 22. **Removed.** (30 November 2026, at the designer's direction.) |
| goal work 19 | 19. **Moved to the survey goal file.** The designer's statement on "Survey the engine before considering any prior" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 1, and not here. |
| goal work 20 | 20. **Moved to the survey goal file.** The designer's statement on "The survey runs back to front" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 2, and not here. |
| goal work 21 | 21. **Moved to the survey goal file.** The designer's statement on "Syzygy can measure the engine where it reaches" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 3, and not here. |
| goal work 22 | 22. **Moved to the survey goal file.** The designer's statement on "Solved up to certainty within x" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 4, and not here. |
| goal work 24 | 24. **Moved to the survey goal file.** The designer's statement on "The survey is an operation of F" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 5, and not here. |
| goal work 25 | 25. **Moved to the survey goal file.** The designer's statement on "What the survey outputs is variable" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 6, and not here. |
| goal work 26 | 26. **Moved to the survey goal file.** The designer's statement on "A Syzygy table is not an irreversible segmented boundary" is a statement on the survey, and it is recorded in the survey goal file (`boundary_board_states_f_p_survey_goal.md`), §1 item 7, and not here. |
| survey goal 23 | 23. **Removed.** (30 November 2026, at the designer's direction.) |
| survey goal 37 | 37. **Moved.** (30 November 2026, at the designer's direction.) It concerns the KRvK example and is now in `boundary_board_states_f_p_survey_empirical_record.md`, §1, statement 11. |
| survey goal 39 | 39. **Moved.** (30 November 2026, at the designer's direction.) It concerns the KRvK example and is now in `boundary_board_states_f_p_survey_empirical_record.md`, §1, statement 12. |

Goals general 4 to 6 and 8 to 12 and exact check 13 to 27 are lost, and the designer stated that they are unrecoverable. The gap in the numbering is real, and they are not rebuilt from summaries. The notes in goals general (opening) and survey goal §5 say so and are unchanged.

## 6. Removed from the set

Only text that was checked against its original and found redundant was removed.

| Removed | Where it was | Characters | Check made | Original |
|---|---|---|---|---|
| Copied blocks 1.1, 1.2 and 1.3 and their introduction | goal work §1 | 17,817 | Reading 43 and reading 58 compared whole after collapsing whitespace: identical. All 30 open items of 1.3 found word for word in construction §3 | construction readings file reading 43 and reading 58; construction file §3 |
| Title lists 1.4 and 1.5 | goal work §1.4, §1.5 | 4,090 | All 53 title lines compared with the item and reading titles of the construction file: identical | construction file items and construction readings file readings, by number |

The removed text is in `goal_docs_refactor_audit/removed_units.md`, outside the document set. Statement 1 of the survey goal file and the three other stubs were not removed: statement 1 is in the history file and the stubs are in §5 above.

## 7. Revision marks as they stand in the text

Where a statement carries a revision mark, its text is the revised wording. The marks below are as written, and the session has added nothing to them.

| Statement | Mark in the text |
|---|---|
| survey goal 1 | Revised 4 December 2026 by statement 77: the survey does not depend on the engine's native choices. Statement 77 says statement 1 was stated prematurely. Now in the history file |
| goal work 1 | (23 November 2026, revised 1 December 2026) |
| survey goal 15 | (29 November 2026, revised 1 December 2026) |
| survey goal 17 | (29 November 2026, revised 1 December 2026) |
| survey goal 27 | (30 November 2026, revised 1 December 2026) |
| survey goal 32 | (30 November 2026, revised 1 December 2026) |
| survey goal 57 | (1 December 2026, revised later that day) |

## 8. Survey goal statements by theme

The session's reading of each statement's main subject, a first pass for the designer to correct. Some belong to two themes. Statement 1 is in the history file and 23, 37 and 39 are stubs (§5). Statements 16, 18, 19, 20, 25, 26, 52 and 77 were not placed in the earlier proposal and are placed here by the session.

| Theme | Statements |
|---|---|
| The survey as an engine measurement against Syzygy, the earliest framing (statement 1 and 77: revised, see §7) | 2 to 13, 22, 24 |
| What the survey is, its scope, its closed loop, what it does not include, and its application across boundaries | 20, 25, 26, 53, 54, 58, 59, 60, 61, 62, 69, 72, 77, 80, 81 |
| Conditions, generation, the spigot, storage off the window | 14, 15, 16, 21, 27 to 31, 34 to 36, 40 to 47, 67, 68, 79, 82 |
| What a prior holds: child, d-depth, distance, spacing, truth rooted or depth built | 17, 18, 32, 48, 49, 52, 55 to 57, 70, 71, 73 to 76, 86, 87 |
| Navigation and use: the pruned proof tree between priors, no engine choice | 19, 33, 38, 50, 51, 63 to 66, 83, 85 |
| Cost and t | 29, 30, 61, 68, 78, 84, 87 |

## 9. Placements the session made that the designer may want to change

- Only survey goal statement 1 was moved out of the survey goal file, because it is the one the text itself marks as premature. Statements 2 to 13 date from the earliest framing and are kept as current, since nothing marks them revised.
- Plan §6 (stages) moved to the records file, with the commands the designer runs. If the commands should sit with the plan, §6 can go back.
- Plan §7 is a register of choices, many decided, replaced or removed, and it keeps its original title, "Choices awaiting the designer". It is a separate file so that it is read when a choice is touched.
- Agnostic operation §9 ("where each thing is held") stays in place and describes the files as they were; this index is the current map.
- The record's statements are kept. None is a word for word copy of a survey goal statement: the nearest, record 25 and survey 57, differ in wording, and the others share part of their text. They are earlier wording and are not removed.
- Sections that are session commentary (readings, status tables) moved to the history and records files. Whether any is still current is for the designer to say.
- Citations inside moved text that name no file, such as "§6" or "§7" in the plan, were not reworded; they resolve by §4 of this index, and each moved block says so. Citations that name a file and a place that moved (for example "record reading 2") carry a bracketed pointer; the list is in goal_docs_refactor_audit/pointer_insertions.csv.
- Choice numbers (C1 to C53) are cited by number in the code and in the plan. They now live in the choices file; the code was not changed.
