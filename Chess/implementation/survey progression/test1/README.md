# survey_progress

Scope: the survey composition only. Another composition (Syzygy is one) is not bound by anything here.

Applying the survey operation boundary by boundary, downstream first, from the smallest material upward. One piece of
code takes any irreversible segmented boundary by name. For each boundary: a **generator** stores its exits, the
**survey** builds its priors from that stored list and then removes those not needed (**phase 2**), and **play** holds
only the boundary it is in. How a run is compared with Syzygy is set out in `COMPARISON.md`. Written by a session
(Claude) at the designer's request of 6 and 7 December 2026; the choices listed under "Choices made to run" are the
session's and are replaceable.

## The three parts

| Part | Reads | Writes | Statements it follows |
|---|---|---|---|
| Generator (`exits_gen.cpp`), run first, its own process | the downstream boundaries' answers | the exit list: every exit by destination, forced win or uncertain | chaining 13, 29, 32, 35, 39, 40 |
| Survey (`survey.cpp`) | that exit list, fetched by pages. Nothing downstream | priors, and one answer bit per board state | survey 45, 73, 86 to 88; chaining 26 to 29 |
| Play (`play.cpp`) | the current boundary's priors, and its exit list by pages | the games | survey 16, 46, 50; goals general 29; chaining 15 |

## Which machine's storage is measured

The cost model measures the storage of **one machine**. The generator belongs off that machine, on storage of its own,
and feeds it specific information on demand. Its storage is not counted against that machine's (cost model 1.21;
chaining 43). What it puts on the machine, and what is fetched and kept there until deleted, does count, as a measured
cost weighed with the other savings of the operation (cost model 1.22).

| Part | Where it belongs | Where it is in these runs |
|---|---|---|
| Priors of the boundary in play | the machine | the machine |
| Directory of that boundary's exit list, and the page last fetched | the machine | the machine |
| Construction's moves, moves backwards and value table | the machine, in progression | the machine |
| Exit lists | the generator, off the machine | the same disk, read by pages |
| Downstream answer bits, and the generator process that reads them | the generator, off the machine | the same disk and machine |

**Nothing is off-host in these runs** (chaining 46). The generator's files use this machine's storage, so no limit is
mitigated in fact. What is shown is which parts the machine would have to hold and what it would fetch. Latency of
fetching has not been added or varied.

## What is here

| Path | What it is |
|---|---|
| `goals/survey/` | The code that runs inside the engine. Self contained. |
| `tools/survey.py` | Lists boundaries and dependencies; runs generator then survey, downstream first; state check; summary. |
| `tools/play_test.py` | The same starting positions played by the survey and by Syzygy, counting pages read. |
| `tools/compare.py` | Sizes, window, pages and speed against Syzygy, material by material (`COMPARISON.md`). |
| `tools/check_exits.py` | Checks the stored exit lists with python-chess, sharing no code with the generator. |
| `tools/sample_check.py`, `tools/numbers_py.py` | Random states checked with python-chess; the numbering written again in Python. |
| `dependency_map/` | Every boundary up to 4 men, downstream first, with where its exits can lead. |
| `records/` | What came out of finished runs. One folder per settings. |
| `runs/` | Where your runs write. Not kept in the repository: the code makes it again. |

In `goals/survey/`: `naming.h` (names and numbers), `moves.h` (moves and exits, read by all three parts), `exits.h`
(the stored list and its reader), `segment.h` (a boundary for the survey), `play_segment.h` (a boundary for play),
`priors.h`, `between.h`, `construct_depth.h` and `orient.h` (phase 2), which are stage C's with marked changes,
`packed.h` (the priors file play loads), `bits.h`, `check.cpp` (state check).

## Run it on your machine

You need the engine with the goal bridge (built with `goals=yes`), Python 3, `pip install chess` for the checks and the
play test, the 3 and 4 men Syzygy `.rtbw` and `.rtbz` files for the checks, and about 600 MB of disk for a run up to
4 men. `ARCH` below must be the one your engine was built with.

    cp -r goals/survey  PATH/Stockfish/src/goals/survey
    cd PATH/Stockfish/src
    for g in exits_gen survey play check; do make goal GOAL=goals/survey/$g.cpp goals=yes ARCH=x86-64; done

Then from this folder. All 3 men takes seconds (the settings are window 8, spacing 2, phase 2 unless you give others):

    python3 tools/survey.py run   --src PATH/Stockfish/src --out runs/w8 --men 3
    python3 tools/survey.py check --src PATH/Stockfish/src --out runs/w8 --syzygy PATH/syzygy
    python3 tools/check_exits.py  --out runs/w8 --syzygy PATH/syzygy
    python3 tools/play_test.py    --src PATH/Stockfish/src --out runs/w8 --syzygy PATH/syzygy
    python3 tools/compare.py      --syzygy PATH/syzygy --out runs/w8

Up to 4 men (`--men 4 --jobs 2`) took 90 minutes on 2 cores. The play test at window 8 took about 50 minutes.

One boundary and everything it depends on:

    python3 tools/survey.py run --src PATH/Stockfish/src --out runs/w8 --boundary "kpvk wpa2"

A run can be stopped and started. Other settings go to another folder (`--window`, `--spacing`, `--phase2`).
`--window 6 --phase2 0` gives the settings of the earlier run.

## Naming a boundary

    krvk                       rook and king against king
    kqvkr                      queen against rook
    kpvk wpe5                  White pawn on e5
    kpvkp wpe4 bpd4 epwe       White's e-pawn has just stepped two squares

White is the side whose forced exits are surveyed. Black's are the boundary with the colours exchanged, which is its
own name. A boundary with pawns and its left and right mirror are surveyed once.

## What was run

Every boundary of at most 4 men without castling rights: 2,060 boundaries, depth built, spacing 2, no tablebase read
by generator or survey. One cloud machine with 2 cores and 7.8 GB.

| Folder in `records/` | Window | Phase 2 | Note |
|---|---|---|---|
| `w8_s2_phase2_up_to_4_men` | 8 | yes | The designer's choice of 7 December 2026 |
| `w6_s2_up_to_4_men` | 6 | no | Earlier run. Phase 2 was left out by the session: not a result for the survey's storage |

The two differ in window and in phase 2 together, so on the whole set the difference is not split between them.

### Correctness, window 8

| Check | Result |
|---|---|
| Board states against Syzygy WDL | 187,870,299: no false wins, no missed wins |
| Exit moves checked against the stored lists (python-chess, 40 states per boundary) | 128,763: none missing, none misclassed |
| Random states checked with python-chess | 103,000: no false or missed wins |
| Play to mate, Black resisting by Syzygy | 800 of 800 games |

Distances to mate are not checked.

### Size of the priors (`compare_summary.txt`, `compare_materials.tsv`)

| Bytes, all materials up to 4 men | Window 6, no phase 2 | Window 8, phase 2 |
|---|---|---|
| Priors kept | 11,869,741 | 1,664,347 |
| Priors files | 64,295,717 | 9,298,232 |
| Syzygy WDL | 1,262,704 | 1,262,704 |
| Syzygy WDL and DTZ | 4,346,656 | 4,346,656 |
| Priors files over WDL and DTZ | 14.79 | 2.14 |

On the generator's side, not part of the figures above: exit lists 477,108,510 bytes as written, in both runs, and
downstream answer bits, 32,988,032 bytes at window 8.

At window 8, by count of men and pawns:

| Material | Share of board states held | Share that would break even at this entry width | Priors files over WDL and DTZ |
|---|---|---|---|
| 3 men, no pawns | 0.0371 | 0.0169 | 2.20 |
| 4 men, no pawns | 0.0288 | 0.0095 | 3.05 |
| 3 men, pawns | 0.0036 | 0.0198 | 0.25 |
| 4 men, pawns | 0.0025 | 0.0038 | 0.71 |

- The priors are smaller than WDL and DTZ in 21 of 35 materials, and larger over the whole set. Some of the 21 have no
  forced win to speak of.
- A small priors file is read together with what it fetches and searches. 1,724 of the 2,060 boundaries keep no prior:
  in 1,670 the window's search reaches an exit or mate unaided and the generator's list holds what lies past the exit,
  and 54 have nothing to resolve.
- The scaling test of cost model 2.8: from 3 to 4 men the share held fell, and the share that would break even fell
  faster. Without pawns it went from 2.2 to 3.0 times break even, with pawns from 0.18 to 0.66. Two steps are not a trend.

### The storage window and what play reads, window 8

800 starting positions (20 per material, from White-to-move states the survey resolved), 4,096 byte pages.

| Median per game | Survey | Syzygy |
|---|---|---|
| Held at one time, if held whole | 24 KB (current boundary) | 205 KB (the material's files and all downstream) |
| Pages read, part by part | 57 | 15 |
| The same, games longer than one ply only (639) | 97 | 19 |
| Board states walked per move | 71,059 | not the same unit |

- Held whole, the survey's is the smaller in 436 of 800 games. This is the measure of goals general 29. The survey's
  figure is the priors, the list's directory and one page; the list itself is the generator's. Syzygy is counted as
  holding whole files, which a memory map need not do. The largest priors file of one boundary is 1,783,015 bytes.
- Part by part, the survey read fewer pages in 59 games, the same in 45, more in 696. Of the games longer than one
  ply it read fewer in 19.
- Pages fetched from the generator's list are 60% of what the survey reads.
- The search is the price: at window 6 without phase 2 it walked 3,898 board states a move.

## Progression: what the machine holds, and what it fetches

| Measured | Figure |
|---|---|
| Largest working storage of one boundary (KQvKR): moves, moves backwards, value table | 495,443,624 bytes |
| Pages read from the generator's list while laying out the boundaries, summed | 417,861,177 |
| Different pages among them, counted per boundary and summed | 54,133 |
| Most different pages for one boundary | 733 (3,002,368 bytes) |

The reader keeps only the last page, so it asks for the same pages again and again. **Calculated**: a reader that kept
every page it touched would read 54,133 pages in all, at a cost of at most 3,002,368 bytes of the machine's storage for
a boundary. Where the balance sits is a choice under the cost model (chaining 27), and it depends on the latency of the
storage chosen (survey 47), which no run has varied.

## Bottlenecks found, and where each could be worked

Figures marked **calculated** are not built, and say nothing about the cost of reading such a layout part by part.

| Bottleneck | Measured | Term it acts on | Open front |
|---|---|---|---|
| Construction lays out a whole boundary at once | about 0.5 GB for a pawnless 4 men boundary | storage, in progression | **Calculated**: about 64 times that, near 32 GB, for a pawnless 5 men boundary: more than this machine. Part-wise calculation under a ledger, fetching and deleting (chaining 45). Not built |
| Requests to the generator's list | 417,861,177 page reads of 54,133 different pages | speed | What the reader keeps; how the list is addressed (survey 40); latency of the storage chosen |
| Long mates without pawns | 26 boundaries hold 87% of the priors; KBNvK 310,084 | R | Window, spacing, and a phase 2 that also moves or replaces priors (only removal is built) |
| Entry width. Every key is written in full | 44 bits an entry | c | **Calculated**: keys as gaps, priors 6.1 MB, 1.41 times WDL and DTZ |
| Search between priors | 71,059 board states a move | speed | Window against R; another search between priors |
| Phase 2 time | 6,716 s against 2,093 s of construction; the slowest boundary 25 minutes | producing | Which board states are tested again; order of removal |
| Size on the generator's side. Each boundary has its own list, so what is downstream is written again for every boundary that reaches it | 477 MB; 43,306,500 winning records | the generator's own storage, off the machine | **Calculated**: winning records only, as gaps, 29 MB. One bit per destination board state, stored once, 33 MB, or 2.3 MB through a general compressor. What the generator carries, and passing it from generator to generator (chaining 30, 44) |

## What this tests, and what it does not

- It tests that the survey can be built from a stored list of exits without opening anything downstream, be thinned by
  phase 2 with every won board state still resolved, and be played to mate holding one boundary at a time.
- It does not show an overall storage saving over Syzygy at these settings and this size, and does not show how larger
  sizes go.
- Neither side's encoding is matched: Syzygy is compressed, the survey's files are not. Cost model 1.5 asks both to be
  optimized as far as they can be before the comparison is a proper one.
- One window, one spacing. Spacing was not varied on the whole set.
- Not covered: storage that is in fact off-host, latency of fetching, time per move, part-wise progression under a
  ledger, information passed from generator to generator, castling, the 50 move rule, distances to mate, and 5 men or
  more.

## Choices made to run

Each is marked in the code. `grep -rn "VARIABLE FRONT" goals/survey` lists them.

- The generator here is a stored list that is searched (survey 45). It is not a generator whose structure is the
  addressing (survey 40). How exits are produced and what is carried for them is open (chaining 43).
- The exit list: 5 byte records (destination number, class), forced wins first, searched by pages with one page kept.
- The generator and the survey each go through every board state and legal move of the boundary.
- Value: plies to the first exit or mate.
- Play loads the current boundary's priors whole and drops everything on leaving it.
- Phase 2 removes priors only, at most 10 passes, lowest value first.
- A number: the two kings, 64 squares for each other piece, the side to move. Pawn squares belong to the name.
- Eight symmetries without pawns; the left and right mirror with pawns.
- The two bishop colours are surveyed under one name, so such a name holds more than one boundary.
- White holds the priors. Castling rights are taken as gone.
- Window and spacing are the same for every boundary.

## Changes to stage C's files

- `construct_depth.h`, "CHANGED FOR ANY BOUNDARY": a line may end where the other side's own reply is an exit.
- `priors.h`, "ADDED FOR THE PLAY COUNT": reports which keys are asked for. It changes no result.
- `orient.h`, `between.h`, `priors.h`, "CHANGED FOR SPEED": phase 2 tests again only the board states whose answer a
  removal can change, and keeps what it has already worked out. On KRvK (windows 6 and 8), KQvK, KRvKR and one KRvKP
  boundary (window 8) the priors files are byte for byte the same as with stage C's way of choosing what to test again.
  On KRvK the counts are also stage C's own.

## Going further

- Keep each set of results under `records/<settings or change>/`, so each says what it ran under.
- Each front above can be tried on a few boundaries first (`--boundary`), and `compare.py` run on the folder.
- 5 men: not run. A pawnless boundary with three pieces besides the kings has about 242 million numbers, which this
  code's numbering and in-memory tables do not carry.
