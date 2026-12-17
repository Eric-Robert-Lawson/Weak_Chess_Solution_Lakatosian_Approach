# active

The files a session is given at the start: the survey and Syzygy composition as documented now, the cost model and the working protocol.

**Newer understanding.** `boundary_board_states_f_p_program_overview.md` (dated and bounded to 16 December 2026, 18:15) supersedes this file on where the program stands. Read it first for that. The paragraphs below from "Where the program stands, and why work stopped here" through "A session picking this up" are the designer's account of 6 December 2026, kept as written, and are read as that account of that date. For the reading order, the folder layout and the pointers below, this file still holds. A later overview or later dated file supersedes the overview in the same way.

**Reading order.** The overview above, then `onboarding_protocol.md` in full. Then the index of the goal files (`boundary_board_states_f_p_goal_docs_index.md`), which holds the tiers: tier 1 is goals general (statements 14, 15, 33 and 35 first) and the agnostic operation file §1 to §5; tier 2 is the survey goal file and the plan §0 to §5, for survey or code work; tier 3 is the rest, when a question touches it.

**The program in one paragraph.** The program surveys the landscape of compositions of integrated specifications, to extend the frontier of certainty for the weak solution of chess under the cost model. The survey operation is one composition and the Syzygy approach is another (goals general 33, 35). Everything in this folder is the documentation of that.

**Where the program stands, and why work stopped here.** (The designer's account, 6 December 2026, offered for his correction.) The survey operation is closed as agnostic across segments and is applied to KRvK and KRvKR (survey chaining 41). The next work is to test it empirically and to scale it, measuring it against Syzygy. Work stopped at this point for practical reasons, and not for a gap in the approach. True off-host storage for the generator is not implemented. The machine the designer works on is not suited to being pushed reliably to its storage limit, and setting up the off-host storage the generator demands needs resources he does not have as an individual at present. Pushing the machine to its limit is judged risky, and a session does not propose it.

The merit of the approach is not established, and the program does not claim it. What stands regardless is the approach itself: a disciplined, systematic way for a community to put the question of which configuration of integrated specifications scopes the frontier for the weak solution, with the cost model stating the trade offs and with any other composition able to be set beside it. The merit can scale with the machine. The survey ties its speed side to the machine's specification (goals general 30 and 31, cost model 20), so a better machine delivers results in less time, allows more of the priors to be built, and extends how far certainty reaches in play. Priors built on a weaker machine serve a stronger one, and each result is recorded with its machine and configuration.

A session picking this up should treat the two examples as the foundation to scale from, and should be able to return to this point with little onboarding. It should not read the stopping point as an open question about the approach, and it should not read the machine limit as a flaw in it.

**Not read at the start.** `file_finding_aid.md` is for looking a statement up. The records, history and provenance files are tier 3.

**Other folders.** `implementation` when the work touches the code, the engine bridge or the survey runs (start with its `sf19_README.md`). `fp_architecture` when the work touches the F/P architecture or the design record of the bridge. `foundations` is read-only and is read where the goal files cite it. `d_depth_and_engine_line` and `ideas_to_return_to` are history and ideas, and are not attached unless a question touches them.

## Two uses of the bridge

> Moved on 6 December 2026 from the former onboarding protocol, §7, item 15, text unchanged, because it concerns the goal files in this folder.

15. Priors can be applied in two ways. Through a bridge they are fed back into the evaluator, which is preferred and the more optimal. Without one, the evaluator's outputs are evaluated against the priors outside its evaluator state, which is what is forced if a bridge cannot be managed. Goal work statements 2, 4 and 7 were made within the second, and engine integration §1 item 6 (the engine is a black box that does not consider the irreversible segmented boundaries in its choices) describes an engine without a bridge. Construction item 99, goals general 16 to 20 and goal work 28 add the first. A conflict on the priors front is almost certainly a confusion between the two. Goal work statement 12 also uses the word bridge, for the priors between accumulated certainty and the engine's variance, which is a different use.
