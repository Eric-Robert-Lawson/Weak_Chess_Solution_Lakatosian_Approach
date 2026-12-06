# implementation

The executable implementation of the program on Stockfish 19. Start with `sf19_README.md`: it says what each layer is, how they fit, how to build and run, what the survey composition does, and what has been shown and what is not built.

**Layout** (as `sf19_README.md` §1 has it). `bridge_stage_final/` is the engine side: `bridge_stage_final.patch`, which applies by itself to unchanged `sf_19` and replaces every earlier stage patch, and its `README.md` with the build steps and the sanity test. `survey final/` is the goal side: `survey_composed.zip` (KRvK, stages A, B and C composed) and `krvkr_survey.zip` (KRvKR, with the first build of stage D: `exits_gen.cpp`, the stored exit list and `KRVKR_EXITS`). Each zip has its own `README.md` with its commands, settings and checks.

**Not here.** The `fp` Python package (`fp_code.zip`). The designer stated on 6 December 2026 that it is an outdated Python template that the bridge was constructed from, and not the implementation. It is not attached for code work. The earlier stage patches are history and are not applied on top of the final one.

**Where the rest is.** The design record of the bridge is `../fp_architecture/boundary_board_states_f_p_stockfish_bridge.md`, and the documents on the survey are in `../active/`. Section 7 of `sf19_README.md` lists them.
