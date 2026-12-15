# F Goal: The Storage Protocol (The Survey's Finished Table as One Joint File, Compared With Syzygy's Files, for Any ISB)

**Status.** Written on 14 December 2026, at the designer's direction (13:27 and 13:29), and revised at his direction (19:07, 19:12 and 19:14), in its own file so that it can be dropped if it proves not viable. It is a procedure, not a result: it records no measurement and no figure. It writes as steps the test that `boundary_board_states_f_p_survey_operating_loop.md` section 2b and statement 33 leave open: to put the survey's finished table into one stored array through Syzygy's index, piece order and compression, and compare its size with the Syzygy files that cover the same board states. It adds no primitive, changes no other file and does not touch the hard core. It belongs to the protective belt. Nothing else points to it, so removing it leaves no other file changed.

**How to read it.** `[loop n]` is a statement of the operating loop file and `[loop 2b]` its section 2b. `[storage form n]` is a statement of `boundary_board_states_f_p_survey_storage_form.md` and `[storage form 4]` its section 4. `[generator n]` is a statement of `boundary_board_states_f_p_survey_generator.md`. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. "The instrument" is Syzygy's own compressor, used as described in section 1. "Free entry" is an index at which the stored value is not a claim (a don't-care).

---

## 1. What it is for, what it compares, and what the instrument is

1. **The direction** (the designer, 19:12 and 19:14). The form being optimised is one stored array in which each entry carries the survey's finished information for a board state, the kind and the level together, so that no information is held twice. The survey operation does not segment the result into a WDL part and a DTZ part, and the designer's statement is that the separation of the two is not an architectural requirement. The aim has two steps. The first is to show a saving relative to Syzygy's stored files for the same board states. The second is to determine whether more saving can be had.
2. **The content is the same function** [loop 2b, item 1]. Check D.1 confirms it for each application, and the protocol is not about it. It measures what the survey's finished table costs as one stored array, against the Syzygy file or files that cover the same board states.
3. **The unit is the ISB, and an ISB is not defined by a piece combination.** A pawnless ISB is the Syzygy table apart from the metric variants. A pawnful Syzygy table is the union of ISBs over pawn placements [loop 2b, item 3]. The reference is therefore whichever Syzygy file or files cover the ISB's board states, and the pairing of an ISB, or a set of ISBs, with its covering reference is stated at each application. For an ISB that is a slice of a Syzygy table (one pawn placement, say) the mapping from the ISB to the slice is not specified here.
4. **The reference, however obtained.** The protocol needs the Syzygy file or files that cover the ISB. They can be published files or files produced by running Syzygy's generator on the table. The reference is the comparison object and never a source of values for the survey.
5. **The instrument.** Syzygy's compressor (its index, its handling of don't-cares, its pair compression and its block layout) is run on an array that the protocol builds. It is a measuring instrument for the size of an array, and no value of the survey comes from it. Syzygy is one composition of integrated specifications, not ground truth. What the protocol shows is what the survey's table costs under that composition [loop 35]. The joint file is not an existing Syzygy format. It is an array the compressor can write, and its decoding is checked in D.3.

---

## 2. What the survey supplies, for each board state of the ISB

All of it comes from the survey operation. Nothing is read from a tablebase.

- its kind: win, loss, or unresolved (a draw);
- its level, for a win or a loss;
- the exit flags: has a winning exit, has a drawing exit, has a losing exit;
- legality: a board state is legal if the ISB's enumeration contains it.

---

## 3. The procedure

**A. Take the reference's layout.** From the reference file's header, read the piece order, the symmetry reduction and the index. This gives the index function. Map every board state of the ISB to its index. In a table that is symmetric in colour, the two colours' states map to one index, and they must agree in kind, level and flags. An index that no legal board state maps to is illegal.

**B. Build the joint array.** One symbol for each index:
- illegal: free, any value;
- the state has a winning exit: free, any value (the win is given by the exit generator, as Syzygy's capture-given win is);
- every other index: the survey's kind and level together, a draw being a symbol of its own. Each distinct pair of kind and level is one symbol, ranked by frequency as the compressor requires.

The level is the survey's unit, converted by the convention of [loop 2b, status], which is to be settled. The reference may store levels in a coarser unit than the survey's, and a finer unit holds more information. The unit used is stated at each application, so that the comparison is of like with like. The cursed wins and blessed losses of the fifty-move rule need the distance counted to the next zeroing move in Syzygy's convention [loop 2b, item 4], which is also to be settled.

**C. The reference side.** The reference's own stored files for the same board states, with their sizes as stored, split into header and dictionary, index tables, size tables and data.

**D. Checks. No size is compared until these hold.**
1. **Agreement.** At every entry that is not free, the survey's kind and level equal what the reference's files give, decoded by index and read through the convention of B. A difference stops the application, as it is a difference of content or convention.
2. **The instrument.** The reference's own stored arrays, decoded in full and fed to the instrument with the same parameters (block-size cap, minimum pair frequency), reproduce the reference's size. If they do not, the parameters are not those of this table.
3. **The decoding.** The joint file, decoded by index, reproduces the array of B on every entry that is not free.
4. **The comparison.** The joint array of B, fed to the instrument in the reference's order, gives the size to set against the size of the reference's files taken together. This is the test of [loop 2b].

**E. Variants, for the second step of the aim.** Each is a rule for building the array, fed to the instrument under the same checks. They are the questions of [storage form 5, item 1] written as measurements.
1. **The treatment of free entries.** A free entry is a permission and not a requirement, so each class of free entries (illegal, exit-given wins, drawing exits, losing exits) is freed or kept as stored entries according to which gives the smaller file, class by class and, where it pays, entry by entry. The extremes are the entries of B; every free entry set to one default value; exit-given entries kept as stored entries; no entry free; draws free.
2. **The index order.** The reference's order; the other orders of the same index digits; the survey's own numbering.
3. **The block-size cap and the minimum pair frequency.**
4. **The level unit.** The survey's; the reference's.
5. **The layering.** Each level of the flood as an array of its own; the cumulative array after each level; the merged array.
6. **The folds of section 4** where they apply.

**F. What is recorded for each application.** The format is below, and no value is given here.
- the ISB or set of ISBs, and the reference that covers it, with its size split as in C;
- the number of indices, of legal board states, of free entries by class, and of resolved entries by level;
- for each variant: the file size with the same split, and the order and the parameters used;
- the result of each check in D.

---

## 4. Possibilities for further saving (none of them tested)

1. **One ISB informs another through the mirror** (the designer, 19:07; the session's reading of the board, for correction). An ISB fixes a bishop's square colour [generator 15], and a bishop with a light square and a bishop with a dark square give different ISBs [`boundary_board_states_f_p_survey_boundary_landscape.md` section 2, item 6]. A reflection of the board in a file or a rank turns a light square into a dark one, so it maps an ISB with a light-squared bishop to the ISB with the dark-squared bishop, and a position to a position of the same result. Inside one ISB only the four symmetries that keep square colour fold its states. The other four relate the ISB to its mirror. A Syzygy table with a bishop covers both colours at once, so it holds that information once. Stored as separate ISBs, the survey holds it twice. Whether to store one and derive the other is to be tested. The mirror applies only where the ISB's conditions are themselves mirror-symmetric, so an ISB with a castling right or a pawn placement is not covered by this reading, and whether it applies there is not worked out.
2. **Merging priors** (the designer, 19:12 and 19:14). Where priors are merged, the exits may show a more optimal pathing, and the most optimal is chosen, with saving in storage as the aim. What is merged and how the choice is made is not specified here.

---

## 5. What an application needs

- the reference file or files for the ISB, with the pairing stated (section 1, item 3);
- the survey's finished table for the ISB, with kind, level, exit flags and legality for each board state;
- a reader that decodes the reference's stored symbols by index and gives its header;
- the instrument, with the reference's parameters.

The scripts the session used are tooling, delivered separately as `storage_protocol_scripts.zip` with a readme, and are not part of this file. Section 7 states what they implement.

---

## 6. What the protocol does not cover

1. **The speed of a probe.** It measures stored size only, and no step measures time.
2. **Syzygy's own search for the piece order.** It is not reproduced. The reference's order is read from its header, and other orders enter only as the variants of E.2.
3. **The working storage of the flood and the cost of regenerating the entries left out.** The protocol measures the stored table only. Those are separate terms [storage form 3].
4. **Whether iterative compression can feed the final compression without expanding the compressed form** [storage form 5, item 3]. The layering variants measure sizes and do not answer it.
5. **Table kinds the steps have not been exercised on.** The procedure has been followed on pawnless tables only. Tables with cursed or blessed values, tables whose levels need more than a byte, and pawnful tables with a sub-table for each pawn file have not been tried.
6. **Whether any result transfers from one ISB to another.** That is what applying the protocol across ISBs is for. The file claims none.

---

## 7. Specifications the steps rely on

Read from Syzygy's generator source and from the session's working code, so that nothing has to be rederived. Syzygy's own choices are the session's reading of its source, for correction.

1. **The reference files.** Syzygy's generator, run as `rtbgen <Table>` in a directory, writes `<Table>.rtbw` and `<Table>.rtbz` there. The published hosts may be unreachable, and the generator makes the same files locally. On a machine without BMI2 or zstd it is built with its Makefile changed to `FLAGS = -DMAGIC`, the two zstd lines commented out, and `-march=native` and `-flto=auto` removed from the compiler flags.
2. **The instrument.** The compressor modules of the generator (`compress`, `huffman`, `threads`, `util`, `lz4`, `checksum`, `city-c`) compiled with `-DREGULAR -DTBPIECES=7 -DBMI2 -DUSE_POPCNT -D_GNU_SOURCE -std=c11 -O2 -pthread`, with the generator's source directory given as `-iquote` and not `-I`, since the generator's own `threads.h` would shadow the system header. Three small drivers feed arrays to it, one thread each. The WDL driver takes one or two stored sides. The DTZ driver sets a stand-in value map (the identity, with the same number of values for both classes) and must allocate the WDL buffers before the DTZ buffers or it fails. Both write the file the compressor writes, and the size is the size of that file.
3. **The parameters.** The block-size cap is 2^6 for a WDL file and 2^10 for a DTZ file, as the generator sets them. The minimum pair frequency is 8. The piece count is the table's count with the kings. The same parameters are used for the reference's arrays and the survey's.
4. **The WDL symbols.** 0 to 4 are loss, blessed loss, draw, cursed win and win. The free classes are 5 (at or below a loss), 6 (at or below a draw), 7 (at or below a cursed win) and 8 (any value). The compressor fills a run of free entries from its neighbours.
5. **The DTZ symbols.** A stored symbol stands for a value through the reference's map for the WDL class, and the map ranks the values by frequency. The symbols run from 0 to the number of values less one, and the free entry has the highest symbol. A short run of free entries (under 32) is first filled with the smaller neighbouring symbol if that symbol is below the high-frequency limit, and the rest are filled by pair frequencies. The limit is the first rank at which the counts of the value of that rank, summed over the classes, fall below the number of indices divided by 3500.
6. **The index.** The reference's header gives, for each stored side, the piece order, the symmetry reduction and the factors of the index function. The session computed the index with python-chess's `encode_piece` on the reference's own tables. Identical pieces are taken in ascending square order. In a table symmetric in colour there is one stored side, and the black-to-move states are read through the colour flip, with the squares unchanged for a pawnless table. The WDL and the DTZ file of one table can use different piece orders.
7. **The orientation of the survey's name.** The survey names an ISB with the larger side first, and the same-size sides in descending alphabetical order, so that KQvKR is the survey's `krvkq`. Mapping such a state to the reference's name exchanges the colours and turns the board over: the new white king is the old black king with its square XOR 56, the new black king the old white king likewise, the new white men the old black men likewise, the new black men the old white men likewise, and the side to move is exchanged.
8. **The DTZ alphabet.** The stored symbol for each pair of kind and level is learned from the reference, by decoding it at sample states of each pair, and the consistency is checked. The alphabet is the reference's own. The survey's loss level differs from the reference's loss value by the convention of [loop 2b, status].
9. **The joint array.** Each distinct pair of kind and level is one symbol, ranked by frequency, with the draw a symbol of its own and the free entry the highest. It is compressed through the DTZ-format path, with a block-size cap that is a parameter and the high-frequency limit computed from its own counts. In a table that is not symmetric in colour the reference stores the DTZ for one side only. The joint array then covers that side, and the other side is kept as a WDL array in the total. A joint array for the other side as well is a variant not yet built.
10. **The checks as implemented.** Agreement is sampled at non-free entries by decoding the reference by index. Colour partners are compared by building the array and reading each state back. The instrument is run on the reference's own decoded DTZ array, decoded in full by index. The WDL arrays are in the reference's own order, and the DTZ arrays in the DTZ file's order, which can differ.
11. **A known gap.** For some tables where the DTZ is stored for one side, the entries that the generator frees in the DTZ file are not all identified from the survey's output, so the instrument on the survey's classes can differ from the reference's size. The instrument on the reference's own decoded array is then the baseline for the DTZ.
12. **The survey tool.** The survey operation writes one 12-byte record for each board state: the squares of the pieces, the side to move, the kind (0 unresolved, 1 win, 2 loss, 3 not a board state), the level, and the exit flags (1 a winning exit, 2 a drawing exit, 4 a losing exit, 8 has moves, 16 in check). The survey's board states are already folded by the king's symmetry and by identical pieces. The colour flip of a table symmetric in colour is not folded in the survey's list, which holds both sides to move.

13. **The joint file's layout.** A `.rtbz` file written by the compressor with the reference's own header, so that an engine indexes it as it indexes the reference's DTZ file: the piece-order bytes, the split bit (set when the two sides' material differs) and the stored side, all read from the reference. The data are the joint array of B, one symbol for each index, through the DTZ-format path. A sidecar `<Table>.jmap` in the same directory is text: a comment line, then one line `symbol kind level` for each symbol (symbol 0 is the draw, kind 1 a win and kind 2 a loss, for the side to move, with the survey's level), and a line `n free 0` for the free symbol. At a position where the side to move has a winning exit the file holds a fill value, which is not a claim. In a table that is not symmetric in colour the file covers the stored side only, and the other side stays in its own array. The reader of section 9 needs only this `.rtbz` and the `.jmap`. The file the scripts export is in the DTZ file's index order, which can be larger than the best order of E.2.

---

## 8. Readings from the runs (the session's, unconfirmed, no figures)

Offered for correction. They are what the runs on pawnless tables of up to four pieces support, in words, and none of them is a statement of the designer's.

1. **What was measured is the dense array in Syzygy's index, put through Syzygy's compressor.** The survey's sparse form (resolved entries only, draws absent) was not compressed by a compressor made for it, and only a rough entropy estimate of its listing was made. Compression made for the sparse form stays open [storage form 5].
2. **Matching the reference's size is a check on the instrument and not a goal.** The survey's form is free to differ from Syzygy's choices wherever the size is smaller.
3. **Free entries pay in some places and not in others.** Where draws are rare among long runs of wins or losses, setting free entries to draws breaks the runs and costs the most. Where draws are plentiful it costs little. Exit-given wins as stored entries cost the most in tables where both sides hold pieces, which is also where they occur, since in a table with a lone king a capture leaves a bare draw. Freeing a class has been seen to give a slightly larger file than keeping it in one table, because the compressor fills a free run by a heuristic. The choice is made by size (E.1).
4. **The joint file against the two reference files depends on the table.** It was smaller in some tables, mostly those with many draws, and larger in others, including some where both sides hold pieces. In one table the larger size came from the survey's levels being finer than the reference's stored levels, so the level unit has to be fixed before a comparison is read (B).
5. **The index order changes the size a good deal.** Compressing each level as a file of its own costs more than the merged array, and recompressing the cumulative array after each level stays close to the merged one.
6. **The survey's board states are already folded**, and the unfolded array is many times larger, so the folding is a large part of what the compressed size rests on. The colour flip of a table symmetric in colour is the one fold the survey's list does not use.
7. **Speed was not measured.**

---

## 9. What the engine needs from this (the session's reading, unconfirmed; the reader exists as goal code for the bridge and nothing is timed)

1. **Where it sits.** In the bridge, which is `bridge_stage_final.patch` against the Stockfish 19 source. The engine holds no priors, F, P or loop, and what the program adds is goal code that the engine loads [`boundary_board_states_f_p_stockfish_bridge.md` §1, statements 3, 14, 19 and 20]. The reader of the stored form is therefore goal code. The Syzygy lookup inside the search is an example of where a lookup can sit, and it is not a slot for the program's stored form [bridge §2, readings 1 and 9]. At which of the surfaces of bridge §2, reading 12, a goal asks the reader, and what it does with the answer, is for the goal that uses the stored form to say. The bridge file is not changed by this one.
2. **The reader.** It is a piece, `goals/joint_file.h`, with no `STOCKFISH_GOAL` line, which a master goal file includes [bridge §1, statement 20]. It carries its own reader of the joint file: it maps the file, reads the header, computes the index and decompresses the pair as Syzygy's DTZ reading does. A goal cannot reach functions local to a `.cpp` file (`goal.h`), and the engine's table decoding is local to one, so the piece does not call it. It needs only the joint `.rtbz` and its `.jmap`. It takes the stored symbol as it is and reads it as kind and level through the sidecar. It does not search, and for a board state where the side to move has a capture it reports that the entry may be free. It needs no change to the engine and no rebuild. `goals/joint_probe_goal.cpp` is a master goal file that includes the piece and looks up listed board states when it is loaded, and it changes nothing in the search. Nothing calls the piece from a search point yet.
3. **One lookup.** The joint file would give kind and level from one lookup by one index, where Syzygy needs a WDL probe in the search and a DTZ probe at the root. This is an inference and has not been built or timed.
4. **The file's layout** is fixed in section 7, item 13.
5. **The index.** An ISB is not defined by a piece combination, so the mapping from a position to the ISB and its index is needed in the goal code, and it is not specified here. The piece computes Syzygy's index, which is by piece combination, for a board state without pawns.
6. **Speed.** The probe's speed inside the search has to be measured before any saving in size counts as one (section 6, item 1).

---

## 10. Provenance

Written on 14 December 2026 by the session, at the designer's direction, from his request at 13:27 for a document in its own modular file that detailed the process in an ISB-agnostic form, and his reply at 13:29 that an ISB is not defined in terms of a piece combination and that the reference files are to be obtained. Revised on the same day at his direction. At 19:07 he said that one ISB with one bishop colour can inform the one with the other colour, and the session confirmed that the board mirror gives that relation (section 4, item 1). At 19:12 he directed that the document reflect the joint file as the direction, with a saving relative to Syzygy first and then a search for more, and that the possibility of merging be mentioned. At 19:14 he corrected the session's reading of the merging, which concerns exits and the choice of the most optimal pathing, and directed that the WDL and DTZ split be removed from the document, since it is not an architectural requirement. The test it writes down is the open requirement of [loop 33] as section 2b states it. The unit follows [loop 2b, item 3]. No other file was changed, and no onboarding or index file points to this one yet. At 19:17 he approved adding the missing specifications to this file and the delivery of the code, which gave section 7. The specifications in section 7 were read from the generator's source and from the session's working code, and the build of the instrument, the generator and the survey tool was run again from a clean directory before they were written down. At 19:24 he directed that the document be updated first, to preserve the understanding with the code, and then that the engine code be given with a readme. At 19:26 he asked whether free-entry information can be used when it benefits and not when it costs storage, and that it was never meant to be forced, which gave the wording of E.1 and of section 8, items 1 to 3. At 21:20 he directed that the reader be goal code in the bridge and not a change to the engine's source outside it, since the latter goes against the methodology, and that the documentation be corrected, which rewrote section 9, items 1, 2 and 5. Sections 8 and 9 are the session's readings and were not stated by the designer. It is the session's compilation, offered for his correction.
