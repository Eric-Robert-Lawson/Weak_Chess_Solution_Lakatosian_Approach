# The entry carries no d: change note, 6 December 2026

Follows survey goal statement 88. The entry is the key, the child and the distance to the child. The window stays a setting of the run.

## Files changed

- Code: `priors.h`, `construct_depth.h`, `construct_truth.h`, `orient.h`, `krvk_c.cpp`, `krvkr_c.cpp`, in every copy in both packages.
- Checks: `check_c.py`, `check_krvkr_self.py` (read the entry without d).
- READMEs: a dated note in `README.md`, `README_stage_c.md` and the KRvKR `README.md`; the row 10 wording in the two variable front tables.
- Saved and run files: `saved/krvkr_priors_w6_s2.txt` replaced (no d column). Added `session_output_no_d.txt`, `stage_c_sweep_no_d.txt`, `outputs/no_d/`.
- `d_removed.patch` holds the source, check and README differences.

## Not changed

- No limit on chain length (50 or 75 move rule, or variable) is built.
- The documents of the program (goal, operation, cost model, record files) are not touched.
- The bridge patch is not touched.

## Validation

Old and new were built side by side and run on the same machine: the composed default run, the stage C sweep (truth and depth; spacings 1, 2, 3, 5; windows 4, 6, 8; limits 300,000 bits and 1,000 nodes), the eleven settings of `run_sweep.sh`, the exit generator and the survey from the stored list.

- Saved priors files are the same except for the d column. KRvKR value files and the exit list are byte identical.
- Output lines differ only in timings, machine load, bit figures and the selection lists that rank by bits.
- Passed on the new outputs: `check_survey.py`, `check_c.py` on the 32 files of the sweep (with `--reach 60 --play 10 --cap 60000`; 42 tree plays were over the cap and skipped), `check_exits.py`, `check_krvkr_self.py`.
- `check_krvkr_syzygy.py --all` was not run again: the value file is byte identical to the one it was run on today.
- Not run: the bridge's `bench` and null game test, which need the network file. The goals were built without it.

## What the change does to the selection

In the composed default run, truth rooted spacing 2 (421,770 bits, 511.3 nodes per play) is no longer on the list of points not beaten: depth built spacing 1 window 4 is now lower on both (418,472 bits, 501.6 nodes). In the stage C sweep the same point drops off, depth built spacing 2 window 6 joins (254,001 bits), and the closest point to the target changes from truth rooted spacing 2 to depth built spacing 1 window 4. No point fits the target before or after.

## KRvK, stage C sweep, bits of entries after orientation

| Mode | Spacing | Window | Priors | Bits with d | Bits without |
|---|---|---|---|---|---|
| truth | 1 | none | 21,880 | 743,920 | 743,920 |
| truth | 2 | none | 12,405 | 421,770 | 421,770 |
| truth | 3 | none | 7,926 | 261,558 | 261,558 |
| truth | 5 | none | 4,233 | 143,922 | 143,922 |
| depth | 1 | 4 | 12,308 | 455,396 | 418,472 |
| depth | 2 | 4 | 13,078 | 483,886 | 444,652 |
| depth | 3 | 4 | 13,249 | 490,213 | 450,466 |
| depth | 5 | 4 | 13,249 | 490,213 | 450,466 |
| depth | 1 | 6 | 8,440 | 312,280 | 286,960 |
| depth | 2 | 6 | 7,697 | 277,092 | 254,001 |
| depth | 3 | 6 | 8,434 | 312,058 | 286,756 |
| depth | 5 | 6 | 8,715 | 322,455 | 296,310 |
| depth | 1 | 8 | 6,533 | 248,254 | 222,122 |
| depth | 2 | 8 | 4,762 | 180,956 | 161,908 |
| depth | 3 | 8 | 5,717 | 217,246 | 194,378 |
| depth | 5 | 8 | 6,246 | 237,348 | 212,364 |

## KRvKR, bits of entries

| Window | Spacing | Downstream window, spacing | Priors | Bits with d | Bits without |
|---|---|---|---|---|---|
| 4 | 1 | 6, 2 | 392,459 | 18,838,032 | 17,660,655 |
| 4 | 2 | 6, 2 | 14,512 | 624,016 | 580,480 |
| 6 | 1 | 6, 2 | 392,459 | 18,838,032 | 17,660,655 |
| 6 | 2 | 4, 2 | 16,139 | 710,116 | 661,699 |
| 6 | 2 | 6, 2 | 16,139 | 710,116 | 661,699 |
| 6 | 2 | 8, 1 | 16,139 | 710,116 | 661,699 |
| 8 | 2 | 6, 2 | 16,197 | 728,865 | 664,077 |
| 8 | 3 | 6, 2 | 1,694 | 76,230 | 69,454 |
| 10 | 2 | 6, 2 | 16,197 | 728,865 | 664,077 |
| 12 | 2 | 6, 2 | 16,197 | 728,865 | 664,077 |
| 16 | 2 | 6, 2 | 16,197 | 745,062 | 664,077 |
