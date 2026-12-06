# fp_architecture

The lower level F/P architecture and the design record of the Stockfish bridge, which the implementation in `implementation` follows. The goal files are kept apart from it so that chosen integrated specifications do not contaminate its record (onboarding protocol, §3 rule 10). Read it when the work touches the F/P architecture or the design record of the bridge. The survey and Syzygy composition does not need it to be understood, but the goal files, the cost model and the protocol cite 21 of the construction file's items (40 citations, plus its §3), a few items of the bridge file and the empirical record, and they resolve by file name.

**Files.** `boundary_board_states_f_p_construction.md` (the designer's items 1 to 99, the open items, status, provenance); `boundary_board_states_f_p_construction_readings.md` (the session's readings 1 to 78, moved from the construction file's §2 on 6 December 2026 with their numbers); `boundary_board_states_f_p_empirical_record.md`; `boundary_board_states_f_p_stockfish_bridge.md`; `boundary_board_states_engine_integration.md` (the base of the construction file, cited by it 54 times, read where it is cited). The `fp` Python package that the Code bullets below describe is the early template that the bridge was constructed from, and not the implementation (the designer, 6 December 2026). It is not attached for code work. The implementation is in `implementation`.

## What the files hold

> Moved on 6 December 2026 from the former onboarding protocol, §6, text unchanged, except that the construction bullet names the readings file.

- Stockfish bridge file, approved as a basis on 28 November 2026: §1 the designer's statements (1 to 20, among them the choice of Stockfish 19, what the engine looks up and gets back, the goal loader with inside as the default, its costs, the reach of the programmable front, and that the main objective is mapping the F and P code into the bridge), §2 the session's readings (1 to 15, among them what the Stockfish source shows and where the F and P code stands relative to it), §3 what is open and the build plan with where it stands, a block that is overwritten and not added to, §4 pointers to statements held elsewhere, §5 provenance. The bridge is specified up to the goal front. The next work is goals.
- Construction file (in the repository): items 1 to 99, 30 open items (the readings 1 to 78 are in `boundary_board_states_f_p_construction_readings.md`), a status table and provenance. Items 88, 89, 92, 93, 94 and 97 are marked as moved to the goal work file (89 and 97 as its statements 5 and 6), and item 91 to the goals general file (as its statement 7). The sentence of item 97 on the lower level architecture stays in the construction file. Item 99 is the bridge.
- Empirical record (in the repository): the designer's statements 1 to 11, what the code fixes (§2), what is kept out of the code (§3, items 1 to 23), readings 1 and 2, and a status table.
- Code: the two functions F and P, an engine slot with a wrapper for a UCI engine, a merged structure of a batch, a start from a batch, and stored goals loaded by path. `fp/` fixes no data format for the priors (construction file, item 98; goals general file, statement 15): they pass as given, and P requires only a pair. The d and index format, with its container and its check, is one stored choice, `goals/d_index_priors.py`. There is no exact check, no search and no transformation.
- A stored goal for P, `goals/proof_tree_p.py`, enumerates the pruned proof tree from a batch of board states and holds the tree in the goal. It has stand-in defaults named in its header, and none of them is an answer. `run_proof_tree.py` runs it. It sits on P's side by an early specification, and it may belong on F's side (EC 27, not held). The change is not made, because deciding it now would be premature specification.
- The removed attempt at the exact check was kept outside the deliverables in the earlier workspace. Ask him before bringing any of it back.

## Where newer items differ from earlier text (items 4, 9, 10, 11 and 13)

> Moved on 6 December 2026 from the former onboarding protocol, §7, items 4, 9, 10, 11 and 13, text unchanged.

4. Item 83 defers special notations for transformations that cross into another segment. Items 85 and 86 supersede that.
9. Item 9 (the priors are never forced to zero) and item 81 (what cannot be certified is not added).
10. Item 83 says "mirroring on the rank axis", and start selection §3 says the left-right reflection with files exchanged. He has not stated which is meant.
11. Engine integration reading 20 has a baseline P that keeps every line. Item 81 governs, and the baseline is withdrawn in the construction file.
13. Earlier statements and readings that say what a prior holds, such as construction file items 4 and 79 to 81 and readings 69 and 74, or what a store gives, such as cost model §2 item 7, are read within the integrated specification they discuss (construction file, item 98; goals general file, statement 15). They are not open and are not raised as open. Cost model §2 item 7 was revised at his direction on 27 November 2026 to say so, and again on 1 December 2026 to the current specification.

## Stockfish: what a session can do, and how changes are handed over

> Moved on 6 December 2026 from the former onboarding protocol, §9, text unchanged.

As of 29 November 2026. This describes one session's environment and can change. Check it again before relying on it.

**The bridge is built on Stockfish 19** (bridge file, statement 12). The source is at `https://github.com/official-stockfish/Stockfish`, tag `sf_19` (commit `edb0d9d`), and cloning it worked. A session can read and change it.

**Version 19 compiles in the session with `EXTRACXXFLAGS=-DNNUE_EMBEDDING_OFF`, but cannot be run there with its real network.** A temporary stand-in network, never put in a patch, shows only whether two builds search alike. Version 19 needs its evaluation network file, `nn-1a298aa575a0.nnue` (about 98 MB), which is separate from the source. The session's network filter refused `tests.stockfishchess.org`, the direct download from GitHub was refused, and the public networks repository gives only a large file pointer. What removes this: the designer allows `tests.stockfishchess.org` in his claude.ai network settings (Settings, Capabilities; an admin on a Team or Enterprise plan), or attaches the file, or builds and runs on his own machine. The designer's machine can build and run version 19, and the build downloads the network itself.

**Version 16 can be built and run in the session.** The packaged engine (`/usr/games/stockfish`, installed if absent) writes its network with `export_net`; the file for `sf_16` is `nn-5af11540bbfe.nnue`, and its checksum matched its name. With it in `src`, `make build ARCH=x86-64-avx2` built the unchanged source, and `bench` gave 2593605 twice, the release's own figure. The release figure for version 19 is 2497913 and has not been reproduced by a session. The designer reproduced it on his MacBook Air on 29 November 2026 (bridge file, the build plan at the end of §3).

**How a change to version 19 is handed over.**
1. The designer specifies the change and agrees it before any code is written.
2. The session changes the `sf_19` source and sends the changed files and a patch against the unchanged release.
3. The session says what it compiled and tested, and how. Behaviour with the real network is untested until the designer runs it.
4. The designer builds and runs it, first the unchanged release, then the change, and sends back the output or errors.

A change written for version 16 does not carry over to 19 as it is, since the source is organized differently, and a test on 16 does not show how 19 behaves.
