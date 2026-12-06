# foundations

The reasoning that led to the approach: the main document (`boundary_board_states.md`), the topology file (`boundary_board_state_topology.md`) and the primitive catalog (`boundary_board_state_primitive_catalog.md`). Read-only. The hard core is the main document §14 items 7 to 11, and no primitive is added to the catalog (onboarding protocol, §3 rule 1). The goal files, the cost model and the protocol cite the main document 39 times, only at §14 (items 7 to 11) and §7, so read those where they are cited. The topology file is where the rulings behind §14 items 9 to 11 come from (§8ac, §8ad, §8ae). Read the rest only when a question touches it.

Where newer items differ from the documents in this folder, the difference is deliberate: a later statement changes an earlier one, and the older document stays as it is (onboarding protocol, §2 and §7).

## Where newer items differ from earlier text (items 1, 2 and 12)

> Moved on 6 December 2026 from the former onboarding protocol, §7, items 1, 2 and 12, text unchanged; items 1 and 2 also name documents in other folders (batch composition and calibration in `d_depth_and_engine_line`, start selection in `ideas_to_return_to`).

1. The header [d][index][symmetry condition] in the main document ("The d-depth metric", about line 128), in batch composition (§1.9 item 7, §2 item 31) and in calibration (§1 item 10). Items 85 to 87 do not hold the symmetry condition with an entry.
2. The main document and start selection §3 have folds inside one segment. Item 86 has a transformation carry a position into another segment, with the same priors for both. Reading 73 withdrew an earlier reading that agreed with the main document.
12. The 50-move rule: revised on 29 November 2026. The program follows it, with no limit as a calibration choice (`boundary_board_states.md` §7). The older documents that said it was not followed were corrected that day at his direction. `f.py` ends games with a draw claim, and `structure.py`, which is left unused, ends them at the 75-move rule. The code in the main document §6 still computes the no-limit case.

