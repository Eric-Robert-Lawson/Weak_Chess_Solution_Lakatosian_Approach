# storage_protocol_pawn_survey.patch

A patch to the `storage_protocol_scripts` tree (the zip of 17 December 2026). It adds tooling only. It changes no existing script, and the only existing file it edits is `README.md`, where it appends three sections.

## Apply

From the root of the extracted zip:

    git apply storage_protocol_pawn_survey.patch        # or: patch -p1 < storage_protocol_pawn_survey.patch

## What it adds

| Path | What it is |
|---|---|
| `scripts/survey_pawns/flood_p.cpp` | The survey extended to boundaries with pawns (an ISB is its pieces and pawn squares; en passant is an ISB of its own; every pawn move is an exit; the left-right mirror, and the exchange of the sides where both have pawns, fold the ISBs). It also surveys pawnless ISBs, with the same values as `flood2.cpp`. It is a second survey tool next to `sparse_form.cpp`, which it does not replace. |
| `scripts/survey_pawns/make_pawn_refs.sh` | Builds Syzygy's pawn generator and writes the WDL files of the pawn tables. |
| `scripts/survey_pawns/pawn_check.py` | Compares the survey's pawn ISBs with Syzygy's WDL: legality, class, exit flags (exits taken from the children's WDL; every move is an exit in an en passant ISB). |
| `scripts/four_men/` | Surveys and checks the 25 pawnless ISBs of up to four men: `run_pawnless.sh`, `table.py` (depth and counts per ISB), `syz_check.py`, `rule_check.py` (capture rule against the survey's exit flags), `derive3.py` (KQvK and KRvK derived again bottom up), `r1_check.py` (the one-ply description for a queen or rook against a lone king). |
| `scripts/classification/` | Independent checks of the sentence's classification and exit values for KRvKR and KQvKQ (`*_exit_rule.py`, `*_exit_chain.py`), and `bounded_search.c`, the bounded search from the sentence with no table. |
| `README.md` | Three appended sections with usage for each of the above. |

## Environment

The scripts read their paths from environment variables, like the existing pipeline: `SZ_STATES` (a directory of `states_<name>.bin`), `SZ_REF` (the pawnless Syzygy files), `SZ_PAWN_TB` (the pawn Syzygy files), `SZ_OUT` (where a script writes). They need `gcc`, `g++`, `python3` with `numpy` and `python-chess`, and the Syzygy generator source for the reference files. `naming.h` in `scripts/` is the one already in the tree.

## Order

1. Reference files: `make_refs.sh` (existing) for the pawnless tables, `survey_pawns/make_pawn_refs.sh` for the pawn tables.
2. Build the survey: `g++ -O2 -std=c++17 scripts/survey_pawns/flood_p.cpp -o flood_p -Iscripts`.
3. Pawnless: `scripts/four_men/run_pawnless.sh ./flood_p <outdir>`, then the `four_men` and `classification` scripts with `SZ_STATES=<outdir>`.
4. Pawns: `./flood_p three <outdir>` or `./flood_p four <outdir>`, then `survey_pawns/pawn_check.py <stride> <states files>` with `SZ_PAWN_TB` and `SZ_REF` set. The `four` run takes about twelve minutes on two cores and writes about 1 GB.

## What the patch was tested for

It was applied to a fresh copy of the zip, built, and run. The pawnless survey and the pawn survey reproduced the earlier output byte for byte, and the `pawn_check.py`, `four_men` and `classification` scripts reproduced their earlier agreement with Syzygy. The bounded search was re-run on KRvKR only; on KQvKQ at depth 19 it is slow, and it was not re-run.

## Limits

- Samples, not exhaustive, except where a script says it takes every board state. python-chess rejects some board states the survey counts as valid (impossible double checks), and the checks skip them.
- Castling rights and five or more men are not handled.
- No exit obstruction code is included; none exists.
- These are scripts, not part of any program document.
