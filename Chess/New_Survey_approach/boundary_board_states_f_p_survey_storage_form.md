# F Goal: The Form of the Survey's Output (the Sparse Form, the Compressed Form, and the Storage Differential against Syzygy)

**Status.** Written on 14 December 2026, at the designer's direction, from his statements of 10:06 and 10:17, and extended from his statements of 11:44, 12:07 and 12:18. It is an open front, not a closed one. It takes the open items of `boundary_board_states_f_p_survey_operating_loop.md` §3a that concern the form of the output (item 2, the compressor fit, and items 3 and 4, the sparse form and the tables from a restricted region) and states them as one operation, as he did. It is the session's compilation, kept close to his words and offered for his correction. Section 1 is his. Section 2 is the session's reading, which he confirmed in part, section 3 is the session's note, which he has not confirmed, and section 4 is the session's reading of the Syzygy generator, likewise not confirmed. It adds no primitive, changes no other file and does not touch the hard core. It belongs to the protective belt.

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

11. **Compression during the iterations.** (12:07) The iterations can be compressed during the survey flood operation, which lowers the burden of the completed survey. The information held in the iterative form is shared between the WDL and the DTZ.

12. **The final form.** (12:07) The final sparse form is compressed in the architecture that separates the WDL from the DTZ, with the priors configured to differentiate between the two. A hybrid can emerge that optimizes the iterative compression and then the final compression.

13. **Why two priors.** (12:07) Syzygy keeps the WDL and the DTZ as two separate priors because their compression conflicts when they are in one file. Decoupled, they compress more than they would as one file.

14. **The limit and the open front.** (12:07, 12:18) Iterative compression has an inherent limit, because the final form may depend on extended resolution of the sparse form that was not compressed iteratively. Whether the iterative compression can be constructed so that the final compression is done without expanding the compressed iterative form is an open front, to be resolved directly. If expansion were required, compressing iteratively would serve no purpose, since enumerating the full expanded form and compressing it once would do the same.

15. **Keeping the DTZ.** (11:44) The DTZ can be kept as a storage cost instead of being regenerated from the WDL, and it is managed as is chosen. The true storage cost can be lower with it kept.

16. **The requirement for the comparison.** (12:18) The comparison with Syzygy is apples to apples only if the survey form meets the same random-access architecture as Syzygy. This is a requirement the designer has stated repeatedly.

---

## 2. The session's reading, confirmed in part (10:17: "your understanding is correct with your three points")

1. **Finished levels do not change.** In a level-synchronous flood, a position resolved at a level stays resolved at it. The accumulated result can therefore be appended as completed layers, which can be compressed during the run, the final form being compressed afterwards (statements 11 and 12). The sparse form does not have to be iterated on in place. What the next level needs is the working state: the frontier, whether a position is already resolved, and, for a loss, how many of its moves are still unresolved. That working state is where the storage pressure sits. Syzygy's generator holds it as one byte a position in RAM and compresses once afterwards [loop 2b].
2. **The floods from different exits are not independent for losses.** A win is the best of a position's moves, so partial results combine. A loss needs every move resolved, so partial results cannot be combined without counting. The merge is therefore keyed by position, and all of a position's exit moves have to meet. One way to split it is to reduce each position's exit moves to a single seed before the flood, keyed by position, so that the iterations work on the internal moves alone. That split is the session's proposal and was not separately confirmed.
3. **The unit of iteration is the level.** A level is a sweep seeded by all the exits at once, not one iteration for each exit. Per-exit floods merged afterwards is the modular variant, with the problem in point 2.
4. **The ceiling.** In the exhaustive mode the information in a table does not change with its representation. The savings that change the stored size come from reducing the scope (the region, unreachable ISBs, don't-cares), which belong to the optimal mode [loop 31]. The sparse form saves in the working state and where draws dominate.

---

## 3. What the differential has to compare (the session's note, for correction)

The method asks that what is compared answers the same problem space. It does: the content is the same function, whichever method finds it [loop 2b, item 1]. The terms the session sees, with no figure for any of them yet:

- **The unit** is the ISB. A Syzygy table is the union of the ISBs of a piece combination [loop 2b, item 3].
- **Syzygy's side.** The number of entries in the expanded index of the segment, and what the compressor reaches on that array in the order it chooses. Its working storage during generation is the uncompressed array.
- **The survey's side.** The resolved entries as two priors, the WDL and the DTZ, each compared with the Syzygy prior of the same kind (statement 13). Plus what it costs to say which positions they are, which grows as the resolved share of the landscape grows. Also the working state of each iteration, and the compressed size of the finished layers. The form of the stored arrays, two parts (a class array and a level array) or one array carrying both, is chosen for each ISB by the cost model of `boundary_board_states_f_p_survey_storage_protocol.md` section 3 F. Statement 13 is the designer's account of why Syzygy keeps two files, and that file's section 1 item 6 is the session's reading of why the draws sit in the WDL (the membership), offered for correction.
- **The requirement for the comparison.** The survey form has to meet the same random-access architecture as Syzygy for the comparison to be apples to apples (statement 16).
- **Where the two meet is the ordering.** A sparse form ordered by the same index keeps the geometry and ordering that Syzygy's compression exploits. One ordered by the time of resolution loses them.
- **Stored size and working size** are separate terms for each side.
- **Scope terms** (the region, unreachable ISBs) exist only in the optimal mode, and are not part of the exhaustive comparison.

---

## 4. What Syzygy does, as read from its generator (the session's reading, for correction)

This is the object the survey form is compared with. It is read from the generator source and README of the Syzygy repository (`tbgen.c`, `rtbgen.c`, `compress.c`, `permute.c`, `README`) and from the author's forum posts of 2013, which were read as excerpts. It is one composition of integrated specifications, not ground truth: it is what the survey is compared with, not what the survey has to do. The engine-side probing code was not read.

**What the generator does.**

1. **Two files for each table.** The WDL file is probed during the search and is stored for both sides to move. For a piece combination that is symmetric in colour, one array serves both colours through a colour flip. The DTZ file is probed at the root only and is stored for one side. When the stored side is not the side to move, the probe resolves it with a one-ply search.
2. **The starting form is a full array.** Each file is built from an array with one symbol for each index of the expanded index, held in memory. The generator's flood holds both sides, one byte for each index. The symbols are the WDL values plus don't-care classes: illegal positions, and positions whose result is given by a capture.
3. **The DTZ is encoded given the WDL.** It holds values only for wins and losses, mapped to a frequency-sorted alphabet for each WDL class, in whole or half units. Draws, illegal positions and capture-given positions are don't-cares in the DTZ, so its don't-care set is derived from the WDL and the capture flags.
4. **Don't-cares are assigned before the final compression.** The WDL don't-cares are filled from their neighbours in index order. The DTZ don't-cares are filled using the pair frequencies of the data around them. The author states the aim as setting them to what compresses best.
5. **Compression.** A statistics pass finds which values and don't-care classes occur. A greedy search over the order of the piece types estimates the compressed size by running the pair compressor on sampled segments (the whole table when it is small), re-indexed for each candidate order, and does this separately for each WDL side and for the DTZ. The whole table is then permuted into the chosen order. The pair compression repeats in rounds over the global pair frequencies, and the resulting symbols are Huffman coded. The block size is chosen to minimise the total including the lookup index, within a cap that is set for each file type.
6. **Random access.** A value is read by going through the index to one small block and decoding only that block. The table is never decompressed as a whole.
7. **Independent choices.** The value alphabet, the don't-care set, the piece order, the sidedness and the block-size cap are each chosen separately for the WDL file and the DTZ file.

**The author's stated reasons** (README and posts). The WDL is needed in the search and the DTZ only at the root, so the DTZ is stored for one side only. The DTZ does not duplicate information that the WDL holds. Blocks are kept small so that one value can be extracted quickly. The piece order is found by testing on a subset, because testing on the whole table is too costly.

**What is not established.**
- Why separate files compress more than one file. No source read states that a joint file compresses worse. The stated reasons concern the use pattern and the one-sided DTZ. Statement 13 is the designer's account. The runs of the storage protocol show that it depends on the ISB: a joint array was smaller than the two parts in some tables and larger in others (protocol section 8, item 4, and section 3 F).
- What the don't-care freedom saves for the survey form. It is unmeasured, and it can apply only if the final form is a dense array indexed over the expanded index.
- That Syzygy's choices are optimal. They are one composition.
- The engine-side probing code, which was not read.

---

## 5. What is open

1. The differential itself, written as a calculation.
2. Syzygy's compression in detail. The deep dive has begun and section 4 holds what has been read. Still to read: the index and block layout in detail, the pair compression and the code layout, how the don't-care fill is carried out, and the engine-side probe. Still to determine: whether the don't-care assignment applies to the survey form at all, which depends on whether the final form is a dense array. The designer's placeholder stands in for what is not yet read.
3. The construction of the iterative compression so that the final compression is done without expanding the compressed iterative form (statement 14). An open front, to be resolved directly.
4. How the survey form meets the random-access architecture that the comparison requires (statement 16). An integrated specification still to be specified.
5. Whether the generator can inform the final compression, the iterative compression, or the composition of both. Its cost can be held off storage and regenerated [generator 45].
6. The merge boundary across hosts: the seed reduction of section 2 against the native merge of statement 5.
7. How this meets the off-host network, which is an open front pending access to test [loop 3a, item 5]. This file concerns the form, not the network.
8. Which form of stored array fits an ISB, and which statistics of the ISB predict the two terms of the comparison (storage protocol section 3 F and section 4 item 3).
9. Whether the membership of the resolved positions can be held for less than a class array or a joint symbol costs. The sparse key set of statement 9 is that option, and it is not measured.

---

## 6. Provenance

Written on 14 December 2026 by the session, at the designer's direction, from his statements at 10:06 and 10:17 (1 to 10), and the operating loop file as cited. Statements 11 to 16 and the changes to sections 2 to 4 were made on 14 December from his statements of 11:44, 12:07 and 12:18, and his statement of 11:53 on the two unresolved integrated specifications, the random access and the optimization of the compression, informed section 5, items 2 and 4. Section 4 was added on 14 December, with his approval at 12:45, from the session's reading of the Syzygy generator source, and the open items became section 5. Section 2 is the session's reading, which he confirmed at 10:17 except where stated. Section 3 is the session's note. Section 4 is the session's reading, which he has not confirmed. On 15 December, at his direction (15:54), the form of the stored arrays was recorded as chosen for each ISB (section 3), the measured dependence on the ISB was added to section 4, and items 8 and 9 were added to section 5, from the storage protocol's revisions of 14:29 to 15:23. Statements 12 and 13 are his of 12:07 and are unchanged. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
