# Comparing a run with Syzygy, like for like

Scope: the survey composition only. Another composition (Syzygy is one) is not bound by anything here.

How `survey_progress` compares a run with Syzygy, for any number of men. It holds no figures: those are in `records/`.
The statements cited are the designer's (cost model section 1, goals general, chaining). Section 2 of the cost model is that
file's reading, offered for correction. The arrangement below is the session's, offered for correction too.

## What it rests on

| Point | Source |
|---|---|
| Both stores are to be optimized as far as they can be, or the comparison is not a proper one | cost model 1.5 |
| A saving is expected at scale; a small segment shows the principle | cost model 1.9 |
| Syzygy may win for a boundary, and is then the choice for it | cost model 1.10 |
| Producing and using are costed separately | cost model 1.12, 1.17 |
| What must be in the storage window at once is its own measure | cost model 1.13; goals general 29 |
| The storage measured is that of the machine being modelled. The generator's storage is off that machine and is not counted against it | cost model 1.21; chaining 43 |
| What the generator puts on that machine, and what is kept there until deleted, is a measured cost weighed with the other savings, not a test on its own | cost model 1.22 |
| The storage outside the window is a variable, with limits and costs of its own | cost model 1.15; chaining 27, 39 |
| The program's store is at or below the reference when R*c + G is at most T | cost model 2.2 |
| Say what T includes | cost model 2.6 |
| The two stores state different things | cost model 2.7 |
| Scaling is followed by the share of board states held against the share that breaks even | cost model 2.8 |

## The terms

| Term | In this folder |
|---|---|
| T | The Syzygy files of one material: WDL, and WDL with DTZ. Both are reported |
| R | Priors kept, over every boundary of that material, for either colour's wins |
| c | Bits of an entry, as written |
| G | What the generator puts on the machine being modelled, and what is kept there until deleted (cost model 1.22, 2.1): here the directory of a boundary's list and the page held. It is held boundary by boundary, so it is counted in what is held at one time. The list itself is the generator's and is reported on its own line |
| Share held | R over the board states of the material (both sides to move, board symmetry taken out) |

The unit of comparison is the **material**, because that is what a Syzygy file covers. Every pawn placement and both
colour orientations of the survey are summed into it.

## Where each part sits

Every part is to be placed on the machine or off it, and measured (survey 68).

| On the machine being modelled | On the generator's side |
|---|---|
| Priors; in play, the current boundary's | Exit lists |
| The current list's directory and the page held | Downstream answer bits |
| In progression, the moves, the moves backwards and the value table | The generator's own working storage |

In the runs so far nothing is off-host: the right hand column sits on the same machine and stands in (chaining 46).

## What Syzygy is counted with, and why both

- WDL alone answers win, draw or loss. The survey's priors and the search between them answer whether a side forces a
  win, which is what WDL answers apart from the 50 move rule.
- Converting a win with Syzygy also needs DTZ. The survey's priors convert. So play is compared with WDL and DTZ.
- Neither choice is exact: DTZ holds a distance the survey does not hold, and holds it under the 50 move rule.

## The measures

| Measure | Survey | Syzygy | Not yet like for like |
|---|---|---|---|
| Size of the store on the machine | priors files | WDL; WDL and DTZ | Syzygy is compressed in blocks. The survey's files are not compressed |
| Storage window, held whole | current boundary's priors, its list's directory, one page | the material's files and all downstream files | Syzygy is memory mapped and need not hold whole files |
| Read part by part during play | 4096 byte pages | 4096 byte pages | The survey loads a boundary's priors whole. Fetching them by page is calculated, not built |
| Held in progression | working storage of the largest boundary | not measured (ready files are used) | One sided. The boundary is laid out whole |
| Fetched from the generator | pages and bytes; how often the same page is asked again | none | Latency has not been added or varied |
| Size on the generator's side | exit lists | none | Its own line. Never added to the machine's storage |
| Speed in use | board states walked | probes asked for | Not one unit. No time is compared |
| Producing | seconds | not measured (ready files are used) | One sided |
| Coverage | forced wins, checked against WDL on every board state | win, draw, loss, DTZ | The survey holds no draws as such, no distances, no 50 move rule |

The two window rules answer different questions. "Held whole" is the question of goals general 29: what has to be
present. "Part by part" is what is actually read when both fetch only what they need.

## Rules for reading a result

1. A result holds under its settings: window, spacing, phase 2, mode, layout. State them with it.
2. A figure marked CALCULATED is not built. It says what a change of layout could give, not what it costs to read.
3. Size of the store, window and speed are read together. A smaller store bought with search is a trade, not a saving.
4. The same starting positions, the same defender and the same page size on both sides.
5. Materials with no forced win have next to nothing in them on either side. Do not read their ratios as a saving.
6. Report the generator's side on its own line and never add it to the machine's storage. Anything fetched from it
   counts on the machine for as long as it is kept: pages held, or priors a ledger has not yet deleted. State with a
   priors figure what is fetched from it: a window that reaches an exit moves certainty from the priors into what is
   fetched, so the cost of a small priors file shows up in fetches and in search.
7. Say how many games end in one ply. They read next to nothing and pull a median down.
8. Say what is off-host in the run and what only stands in for it. While the generator sits on the same machine, no
   storage limit is mitigated in fact (chaining 46).

## For any number of men

What is needed for a set of x men:

1. The `.rtbw` and `.rtbz` files of every material in it, to check and to compare. Where none exist, only the survey's
   own figures can be had, and they are not checked against anything.
2. `survey.py run --men x`, or `--boundary NAME` for one boundary and all it depends on. The second reaches a larger
   material along one pawn structure without taking the whole set.
3. `compare.py`, which reports each count of men, with and without pawns, separately.

The scaling test of cost model 2.8: for each step in men, set the share held beside the share that would break even.
A share that falls below break even is evidence; one that does not counts against the approach as specified; neither
proves what happens further on. Two steps are not a trend.

## Limits of what one machine can run

The construction lays out the whole boundary in memory: its moves, the moves backwards (for phase 2), and a value
table of (window + 1) numbers for each board state. These grow by about 64 for each man added to a pawnless boundary.
That is a limit of how this code is written, not of the approach: each is marked as a variable front. This is storage on
the machine in progression, and fitting it to the window is open: part-wise calculation under a ledger, fetching and
deleting downstream priors (chaining 45), or information carried from generator to generator (chaining 44). Neither is
built.
