# Documentation map

Restructured on 6 December 2026 (session proposal, for the designer's review). The program surveys the landscape of compositions of integrated specifications to extend the frontier of certainty for the weak solution of chess under the cost model (goals general 33, 35). The survey operation is one composition and the Syzygy approach is another. The files that state this are in `active/`. The other folders hold the reasoning that led to it, the F/P architecture it is built on, and lines of work that are outdated for it and kept as history or as ideas to return to.

## How to use it

1. **Citations are by file name, and file names are unique.** Nothing was renamed, so a citation such as "main document §14 item 8" or "calibration §1 item 11" resolves to the file of that name, in whichever folder it is now. The table below gives the folder.
2. **One file was split.** The construction file's §2, the readings, is in `fp_architecture/boundary_board_states_f_p_construction_readings.md`. A citation of "construction reading N" resolves there. The construction file's items, open items, status and provenance stay in the construction file.
3. **The goal files keep their own numbering rules.** Where each statement and section of the seven goal files went is in `active/boundary_board_states_f_p_goal_docs_index.md`.
4. **What to attach.** Always: `active/`. For code, bridge or survey-run work: `implementation/` (start with its `sf19_README.md`). For F/P architecture work: `fp_architecture/`. Everything else only when a question touches it. The folders `d_depth_and_engine_line/` and `ideas_to_return_to/` are history and ideas, and nothing in the survey and Syzygy composition depends on them.

## Folders

| Folder | Holds | Bytes |
|---|---|---|
| `active/` | The survey and Syzygy composition as documented now | 514,330 |
| `implementation/` | The executable implementation on Stockfish 19: the bridge patch and the two survey packages | 912,409 |
| `fp_architecture/` | The F/P architecture and the design record of the bridge | 297,726 |
| `foundations/` | The reasoning that led to the approach, read-only | 516,111 |
| `d_depth_and_engine_line/` | The d-depth, piece-wise certification and Syzygy-mining line, kept as history | 109,416 |
| `ideas_to_return_to/` | Outdated integrated specifications kept as ideas | 230,836 |

## Files

| Folder | File | Bytes | What it holds | Attach |
|---|---|---|---|---|
| `active/` | `boundary_board_states_cost_model.md` | 28,632 | The cost model: what the d-depth and child specification advances relative to Syzygy | storage or cost questions |
| `active/` | `boundary_board_states_f_p_goal_docs_history.md` | 18,419 | Superseded statement 1 and the session's readings | when touched |
| `active/` | `boundary_board_states_f_p_goal_docs_index.md` | 19,230 | Index and reading order of the goal files; where every statement and section is | always |
| `active/` | `boundary_board_states_f_p_goal_docs_open_fronts.md` | 27,702 | What the goal files hold open, and what is set aside | before proposing anything |
| `active/` | `boundary_board_states_f_p_goal_docs_provenance.md` | 6,465 | Provenance sections of the goal files | when touched |
| `active/` | `boundary_board_states_f_p_goal_docs_records.md` | 42,757 | Build, run and status records | when touched |
| `active/` | `boundary_board_states_f_p_goal_work.md` | 24,258 | Designer statements for the goal approach (§2) | when touched |
| `active/` | `boundary_board_states_f_p_goals_general.md` | 33,601 | Designer statements on goals in general; integrated specification and composition (14, 15, 33, 35) | always |
| `active/` | `boundary_board_states_f_p_survey_agnostic_operation.md` | 20,063 | The survey operation as one composition of integrated specifications | always |
| `active/` | `boundary_board_states_f_p_survey_empirical_record.md` | 27,736 | Protocol beside KRvK, designer statements on constructing the survey (§0, §1) | when touched |
| `active/` | `boundary_board_states_f_p_survey_goal.md` | 92,895 | Designer statements on the survey (2 to 88), EC statements ported (§5) | survey or code work |
| `active/` | `boundary_board_states_f_p_survey_implementation.md` | 58,911 | The plan for the code (§0 to §5) | survey or code work |
| `active/` | `boundary_board_states_f_p_survey_implementation_choices.md` | 20,973 | The plan's choices C1 to C53 | when a choice is touched |
| `active/` | `boundary_board_states_f_p_survey_segment_chaining.md` | 50,842 | Chaining of segmented dependency units | when touched |
| `active/` | `file_finding_aid.md` | 12,279 | Where each statement range and section is, file by file (kept from the former protocol §6; the index is current) | lookup only; may be left out |
| `active/` | `onboarding_protocol.md` | 36,085 | How to work with the designer and on these files | always |
| `implementation/` | `sf19_README.md` | 16,096 | The implementation README: layers, build and run, what the survey composition does, what has been shown and not built | code, bridge or survey-run work (first) |
| `implementation/` | `bridge_stage_final/README.md` | 3,602 | The bridge's build steps and sanity test | bridge work |
| `implementation/` | `bridge_stage_final/bridge_stage_final.patch` | 75,880 | The Stockfish 19 bridge: applies by itself to unchanged `sf_19` | bridge work |
| `implementation/` | `survey final/survey_composed.zip` | 92,782 | KRvK survey code, stages A, B and C composed in one goal, with its checks | survey-run work |
| `implementation/` | `survey final/krvkr_survey.zip` | 722,780 | KRvKR survey code and the first build of stage D (exit generator, stored list), with its checks | survey-run work |
| `fp_architecture/` | `boundary_board_states_engine_integration.md` | 58,386 | Engine integration as a modular add-on; the base of the construction file (54 citations) | when construction cites it |
| `fp_architecture/` | `boundary_board_states_f_p_construction.md` | 103,046 | The designer's 99 items on the F/P architecture, the open items, status | F/P architecture or bridge design work |
| `fp_architecture/` | `boundary_board_states_f_p_construction_readings.md` | 86,322 | The session's readings 1 to 78 of the construction items (moved from §2) | when a reading is cited |
| `fp_architecture/` | `boundary_board_states_f_p_empirical_record.md` | 21,922 | Developmental record of the F/P code | F/P architecture work |
| `fp_architecture/` | `boundary_board_states_f_p_stockfish_bridge.md` | 28,050 | The Stockfish bridge: priors and goal inside the evaluator | bridge work |
| `foundations/` | `boundary_board_state_primitive_catalog.md` | 133,938 | The three primitives and the admission rule | when a question touches it |
| `foundations/` | `boundary_board_state_topology.md` | 246,004 | The abstract layer; the origin of the designer's rulings behind §14 items 9 to 11 (§8ac, §8ad, §8ae) | when a question touches it |
| `foundations/` | `boundary_board_states.md` | 136,169 | The main document: boundary board states; the hard core is §14 items 7 to 11; §7 the 50-move rule; §15 the Lakatosian accounting | where goal files cite §14 items 7 to 11 and §7 |
| `d_depth_and_engine_line/` | `boundary_board_states_batch_composition.md` | 60,484 | Segmented batch composition and piece-wise certification | history |
| `d_depth_and_engine_line/` | `boundary_board_states_calibration.md` | 21,620 | Calibrating storage against search time with d-depth | history |
| `d_depth_and_engine_line/` | `boundary_board_states_d_depth_applications.md` | 8,828 | Applications of partial d-depth certification: chess study, play analysis | history; cost model cites item 8 |
| `d_depth_and_engine_line/` | `boundary_board_states_syzygy_mining.md` | 18,484 | The Syzygy mining process | history |
| `ideas_to_return_to/` | `boundary_board_states_case_study_otb.md` | 10,514 | A worked over-the-board case study | idea |
| `ideas_to_return_to/` | `boundary_board_states_opening_survey.md` | 68,017 | The anchored opening survey | idea |
| `ideas_to_return_to/` | `boundary_board_states_piece_structure_composition.md` | 8,822 | Piece-structure composition (a removable direction) | idea |
| `ideas_to_return_to/` | `boundary_board_states_start_selection.md` | 135,777 | Where to start: choice regions, mining, staged workflow | idea |
| `ideas_to_return_to/` | `boundary_board_states_syzygy_validation_and_scoping.md` | 7,706 | Syzygy as validation and as the scope of certification (a removable placeholder) | idea |

## Why the live documents still point outside `active/`

The goal files, the cost model and the protocol cite the main document (39 times, only at §14 items 7 to 11 and §7), 21 of the construction file's items (40 citations, plus its §3) and a few items of the Stockfish bridge and the empirical record. These stay in their folders and are found by name. A citation into `d_depth_and_engine_line/` or `ideas_to_return_to/` from a live document carries a bracketed pointer. Inside the older documents the citations to each other were not changed, because the names are the same.

## What was not changed

The `implementation/` folder holds code and READMEs exactly as provided by the designer, except for one bracketed pointer sentence added to `sf19_README.md` §6 on 6 December 2026 (to survey chaining 41), and its own short README. No document was edited except where the audit log lists an edit. Whole-file moves are byte-identical (checked by hash).
