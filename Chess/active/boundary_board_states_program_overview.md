# Program Overview: Where the Program Stands

**As of 7 December 2026.** A short way in for a new reader. It adds no statement: each line points to where the matter is held, and where this file and a statement differ, the statement holds and this file is corrected. It is written by an AI session (Claude) at the designer's direction. AI sessions also wrote the code described here, under his direction. "The designer" is the person whose research program this is.

Pointers in square brackets: [goals n] is `boundary_board_states_f_p_goals_general.md`; [survey n] is `..._f_p_survey_goal.md`; [chaining n] is `..._f_p_survey_segment_chaining.md`; [cost 1.n] and [cost 2.n] are sections 1 and 2 of `boundary_board_states_cost_model.md`; [map] is `..._f_p_survey_boundary_landscape.md`.

## 1. The aim

The program surveys the ways of composing integrated specifications (sets of design choices made together) to extend the frontier of certainty toward a **weak solution** of chess, judged by a cost model that balances storage, speed and coverage [goals 33, 37]. A game is weakly solved when there is a strategy from the starting position, and strongly solved when there is one for every legal position [goals 37, note].

The **survey operation** is one such composition and Syzygy is another. Choosing one does not rule out others [goals 14, 35]. The program is run as a Lakatosian research program: approaches verified as non-viable count as progress [goals 36].

## 2. The survey operation in brief

* The game is cut into **irreversible segmented boundaries**: the pieces on each side together with the conditions that only irreversible moves change. A map names and connects them [map §2].
* An **exit** leaves a boundary or ends the game: a capture, a pawn move or similar condition change, or a final position [chaining 11, 17, 18].
* Work runs **back to front**, downstream boundaries first [survey 2].
* A **prior** is a stored board state that holds a reference to another prior (its child) and the distance to it [survey 32, 55, 56]. A search finds the way between them. A second phase removes priors that are not needed.
* A **generator** produces a boundary's exits [survey 40; chaining 35].
* It certifies forced wins. Draws are left unresolved unless certified [goals 25].

## 3. What is built and checked

All of this is on endings of up to four men, at one setting (search window 8, spacing 2, second phase on). The records are in `survey_progress/records/`.

| Measure | Result |
|---|---|
| Forced wins checked against Syzygy, on 187,870,299 board states | none false, none missed (the 50 move rule is not covered) |
| Play from 800 shared starting positions | 800 mates for the survey, 800 for Syzygy |
| Size of the priors against Syzygy's files, all materials | **2.14 times larger** than win/draw/loss with distance files; 7.36 times larger than win/draw/loss alone |
| The same, by group, against win/draw/loss with distance | smaller with pawns (0.25 at three men, 0.71 at four); larger without (2.20 and 3.05) |
| Data read during a game, median pages | survey 57, Syzygy 15: **Syzygy reads less** |
| Held at once if files are held whole, median | survey 24 KB, Syzygy 205 KB; smaller for the survey in 436 of 800 games. Syzygy need not hold whole files |
| Working storage to build the largest boundary | 495 MB for 2,467,122 board states |

**Read these with care.** The survey's files are not compressed and Syzygy's are. The survey holds no draws, no distances to mate and no 50 move rule. The build lays out a whole boundary in memory before removing priors, so it saves nothing in building. That comes from the code as written. Small endings show the principle, not what happens at scale [cost 1.9].

## 4. Specified, not built

**Off-host storage for both building and play** [chaining 43 to 50; cost 1.21 to 1.26]:

* Resolved priors, the priors being built, and the generator are held off the machine, referred to by the identity of their boundary.
* A **ledger** manages the work, fetching and deleting. The machine's storage is used for that and for fetches. Holding more is an open choice.
* Time is traded for storage. A faster machine can search wider gaps between priors [cost 1.16, 1.23].

**Its limits.** What can be hosted off the machine has a practical limit, and the total can be too large to host at all [cost 1.26]. Nothing off-host is built, and the cost of fetching has not been measured [chaining 46].

A fair comparison states three figures, for building and for play separately, on both sides: what is held on the machine, what is fetched and how long it takes, and the total held off it [cost 2.11].

## 5. What the designer puts forward as contributions

| Contribution | Standing today | What would count against it (the session's suggestion) |
|---|---|---|
| **The survey operation** | Built and checked at up to four men (section 3) | A false or missed win; no gain in any cost measure as endings grow |
| **The off-host composition**, for building and play, toward a weak solution [goals 41] | Specified, not built. New to the field as far as the designer can tell, and he could be wrong [goals 40] | Earlier work with the same composition; once built, no gain over what already exists |
| **The program itself**: generating progress on composition in a systematic way others can engage with [goals 39] | A dated record of statements, corrections and results. No prediction of it has yet been tested | Changes that only explain results after the fact, with no new prediction that holds |

The designer states that the aim is not to beat Syzygy but to move the frontier, and that using time to do so, within an acceptable limit, changes how the problem is viewed [goals 38]. No such improvement has yet been shown.

## 6. Known related work

A short list from two brief searches, not a review. Not finding something does not show that it does not exist.

* **Building tables from disk is not new.** Syzygy's author has published a [disk based generator](https://github.com/syzygy1/tb8gen) for some tables of up to 8 men. Its description and part of its code were read; it was not run. It was not seen to keep sparse priors with search between them [goals 41, note].
* **Storing part and recomputing the rest** was used in the weak solution of checkers ([Schaeffer et al. 2007](https://doi.org/10.1126/science.1144079)).
* **Removing strategy entries while the game stays won** has been studied ([Ehlers and Moldovan 2012](https://doi.org/10.4204/EPTCS.84.1)). It resembles the second phase.
* **A small fast memory with a large slow one** has a formal model, the red-blue pebble game ([Hong and Kung 1981](https://doi.org/10.1145/800076.802486) (not read in full)).
* **A level between weak and strong**, semi-strong solving, has been defined ([Takizawa 2024](https://doi.org/10.48550/arXiv.2411.01029)).

The papers without that mark reached the session as automatic summaries of their text.

## 7. What a reader could check

Suggested by the session, for the designer to change.

1. Is the off-host composition (section 4) already known?
2. Does the back to front construction guarantee that every certified win is a true one?
3. What would a fair test against the disk based generator need?
4. Can a boundary's priors be built without first resolving the whole boundary?

## 8. Where to read next

`00_documentation_map.md`, then `boundary_board_states_f_p_goal_docs_index.md`, which gives the reading order. The code and its run instructions are in the `survey_progress` package.
