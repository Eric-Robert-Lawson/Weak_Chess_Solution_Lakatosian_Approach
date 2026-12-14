# F Goal: The Form of the Survey's Output (the Sparse Form, the Compressed Form, and the Storage Differential against Syzygy)

**Status.** Written on 14 December 2026, at the designer's direction, from his statements of 10:06 and 10:17. It is an open front, not a closed one. It takes the open items of `boundary_board_states_f_p_survey_operating_loop.md` §3a that concern the form of the output (item 2, the compressor fit, and items 3 and 4, the sparse form and the tables from a restricted region) and states them as one operation, as he did. It is the session's compilation, kept close to his words and offered for his correction. Section 1 is his. Section 2 is the session's reading, which he confirmed in part, and section 3 is the session's note, which he has not confirmed. It adds no primitive, changes no other file and does not touch the hard core. It belongs to the protective belt.

**How to read it.** `[loop n]` is a statement of the operating loop file, `[loop 2b]` its section 2b, and `[generator n]` a statement of `boundary_board_states_f_p_survey_generator.md`. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program.

---

## 1. The designer's statements (14 December 2026)

1. **One operation.** (10:06) A large part of the pool of open items is connected into one operation that needs resolution. The exit generator feeding the survey operation's iterative loop gives the sparse form. The sparse form through the compressor gives the compressed form.

2. **What the generator sets up.** The generator spans, for any ISB, the whole landscape of terminal and navigation exits. The navigation exits say which downstream dependencies have to be resolved to inform the optimality of the ISB, so the exits already say what is required downstream. The management of computation and fetching through off-host storage is not part of this statement. Once the downstream dependencies are configured, the back to front flood can run.

3. **What each iteration does.** Each iteration of the flood from the exits informs the optimality proof tree that spawns back to front, flooding the landscape with certainty by retrograde from the exhaustive exit landscape. The information is added to iteration by iteration, up to the sparse formulation.

4. **The sparse form does not emerge compressed.** Each iteration adds information from each exit, and that information has to be built on by the iterations that follow. Either the iteration continues from a sparse form that grows in storage as it progresses, or the iterations are compressed as the sparse form is resolved. The question is whether the full sparse form has to be enumerated in order to compress it, or whether compression can be done during the iterations, so that the work fits the storage window allotted.

5. **The exits as modular tables, and their merge.** Each exit can be stored as a table in itself on a different off-host machine. Where regions of different exits overlap, composing them needs merging logic that decides whether the overlap, with two paths optimal for scoped exits, changes the result. The floods from the exits converge where their proof trees intersect, which links the exits into a composition natively. Merging modularly is extra work and the merge always happens, so baking the processes into each other is efficient, but that removes the advantage of segmenting the storage and the exits.

6. **Compatibility with Syzygy.** The compression of the sparse form may not be compatible with the compression Syzygy uses, which may be formed under the understanding of the exhaustive landscape. If so, the compression has a defined storage ceiling for piece combinations, set by that procedure, and its optimal compressibility depends on reducing the exhaustive landscape scope and on leveraging the geometry and ordering, not on the sparse form. The designer does not fully understand in detail what Syzygy does to reach its compression. He knows the principles of his own process, and works from them against a placeholder value to be discovered and referenced later.

7. **The question.** Does the exit generator into the survey operation give the sparse form, or the compressed sparse form? This is the tension and the problem space to be resolved with certainty, and it is why the items were left open.

8. **Syzygy's compression depends on the expanded form.** (10:17) It depends on the expanded form of the piece combination and on the enumeration and consideration of every board state within it. The procedure itself therefore dictates the storage limit: for a segment of a given scale there is a calculated minimum storage requirement from the maximum compression achievable. That is architecturally limited and not a scalable solution, and it can be determined from the point of design.

9. **The sparse form scales with the draws.** Its potential scales with the draws being unresolved and not explicitly accounted for, so its storage requirement varies with the enumerated outcome, and it may be compressed iteratively through the operation. If storage is considered explicitly during the iterations, and the sparse form is compressed so that the cost model calculably stays near equal to or below the storage requirement of the Syzygy architecture, that would be a huge finding.

10. **The goal.** To understand the cost model calculations of Syzygy and of the survey operation, compared like for like, and the cost model and general principle as a differential analysis of the storage savings from compression. That shows how the process affects storage, and how the compression scales relative to Syzygy.

---

## 2. The session's reading, confirmed in part (10:17: "your understanding is correct with your three points")

1. **Finished levels do not change.** In a level-synchronous flood, a position resolved at a level stays resolved at it. The accumulated result can therefore be appended as completed layers, each compressed once when it completes. The sparse form does not have to be iterated on in place. What the next level needs is the working state: the frontier, whether a position is already resolved, and, for a loss, how many of its moves are still unresolved. That working state is where the storage pressure sits. Syzygy's generator holds it as one byte a position in RAM and compresses once afterwards [loop 2b].
2. **The floods from different exits are not independent for losses.** A win is the best of a position's moves, so partial results combine. A loss needs every move resolved, so partial results cannot be combined without counting. The merge is therefore keyed by position, and all of a position's exit moves have to meet. One way to split it is to reduce each position's exit moves to a single seed before the flood, keyed by position, so that the iterations work on the internal moves alone. That split is the session's proposal and was not separately confirmed.
3. **The unit of iteration is the level.** A level is a sweep seeded by all the exits at once, not one iteration for each exit. Per-exit floods merged afterwards is the modular variant, with the problem in point 2.
4. **The ceiling.** In the exhaustive mode the information in a table does not change with its representation. The savings that change the stored size come from reducing the scope (the region, unreachable ISBs, don't-cares), which belong to the optimal mode [loop 31]. The sparse form saves in the working state and where draws dominate.

---

## 3. What the differential has to compare (the session's note, for correction)

The method asks that what is compared answers the same problem space. It does: the content is the same function, whichever method finds it [loop 2b, item 1]. The terms the session sees, with no figure for any of them yet:

- **The unit** is the ISB. A Syzygy table is the union of the ISBs of a piece combination [loop 2b, item 3].
- **Syzygy's side.** The number of entries in the expanded index of the segment, and what the compressor reaches on that array in the order it chooses. Its working storage during generation is the uncompressed array.
- **The survey's side.** The resolved entries and their values, plus what it costs to say which positions they are, which grows as the resolved share of the landscape grows. Also the working state of each iteration, and the compressed size of the finished layers.
- **Where the two meet is the ordering.** A sparse form ordered by the same index keeps the geometry and ordering that Syzygy's compression exploits. One ordered by the time of resolution loses them.
- **Stored size and working size** are separate terms for each side.
- **Scope terms** (the region, unreachable ISBs) exist only in the optimal mode, and are not part of the exhaustive comparison.

---

## 4. What is open

1. The differential itself, written as a calculation.
2. Syzygy's compression in detail: its index, piece order, don't-care assignment and block layout. It has not been read, and it is the deep dive. The designer's placeholder is the stand-in until then.
3. The form of the flood's working state.
4. The form and ordering of the accumulated result.
5. The merge boundary across hosts: the seed reduction of section 2 against the native merge of statement 5.
6. How this meets the off-host network, which is an open front pending access to test [loop 3a, item 5]. This file concerns the form, not the network.

---

## 5. Provenance

Written on 14 December 2026 by the session, at the designer's direction, from his statements at 10:06 and 10:17 (1 to 10), and the operating loop file as cited. Section 2 is the session's reading, which he confirmed at 10:17 except where stated. Section 3 is the session's note. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
