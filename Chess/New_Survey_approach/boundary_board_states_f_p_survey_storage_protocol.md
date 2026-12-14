# F Goal: The Storage Protocol (Putting the Survey's Finished Table Through Syzygy's Compressor, for Any ISB)

**Status.** Written on 14 December 2026, at the designer's direction (13:27 and 13:29), as the procedure the session followed on KRvK and KRvKR that day, in its own file so that it can be dropped if it proves not viable. It is a procedure, not a result: it records no measurement and no figure. It writes as steps the test that `boundary_board_states_f_p_survey_operating_loop.md` section 2b and statement 33 leave open: to put the survey's finished table through Syzygy's index, piece order, don't-care assignment and compression, and compare sizes. It adds no primitive, changes no other file and does not touch the hard core. It belongs to the protective belt. Nothing else points to it, so removing it leaves no other file changed.

**How to read it.** `[loop n]` is a statement of the operating loop file and `[loop 2b]` its section 2b. `[storage form n]` is a statement of `boundary_board_states_f_p_survey_storage_form.md` and `[storage form 4]` its section 4. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. "The instrument" is Syzygy's own compressor, used as described in section 1. "Free entry" is an index at which the stored value is not a claim (a don't-care).

---

## 1. What it is for, what it compares, and what the instrument is

1. **The content is the same function** [loop 2b, item 1]. Check D.1 confirms it for each application, and the protocol is not about it. It measures what the survey's finished table costs once it is put into Syzygy's architecture, against the Syzygy file or files that cover the same board states.
2. **The unit is the ISB, and an ISB is not defined by a piece combination.** A pawnless ISB is the Syzygy table apart from the metric variants. A pawnful Syzygy table is the union of ISBs over pawn placements [loop 2b, item 3]. The reference is therefore whichever Syzygy file covers the ISB's board states, and the pairing of an ISB, or a set of ISBs, with its covering reference is stated at each application. For an ISB that is a slice of a Syzygy table (one pawn placement, say) the mapping from the ISB to the slice is not specified here.
3. **The reference file, however obtained.** The protocol needs a Syzygy file that covers the ISB. It can be a published file or one produced by running Syzygy's generator on the table. The reference is the comparison object and never a source of values for the survey.
4. **The instrument.** Syzygy's compressor (its index, its handling of don't-cares, its pair compression and its block layout) is run on an array that the protocol builds. It is a measuring instrument for the size of an array, and no value of the survey comes from it. Syzygy is one composition of integrated specifications, not ground truth. What the protocol shows is what the survey's table costs under that composition [loop 35].

---

## 2. What the survey supplies, for each board state of the ISB

All of it comes from the survey operation. Nothing is read from a tablebase.

- its kind: win, loss, or unresolved (a draw);
- its level, for a win or a loss;
- the exit flags: has a winning exit, has a drawing exit, has a losing exit;
- legality: a board state is legal if the ISB's enumeration contains it.

---

## 3. The procedure

**A. Take the reference's layout.** From the reference file's header, for each stored side, read the piece order, the symmetry reduction and the index. This gives the index function. Map every board state of the ISB to its (side, index). In a table that is symmetric in colour, the two colours' states map to one index, and they must agree in kind, level and flags. An index that no legal board state maps to is illegal.

**B. Build the WDL array, for each stored side.** One symbol for each index:
- illegal: free, any value;
- the state has a winning exit: free, any value (Syzygy's capture-given win);
- the state has a drawing exit and its value is a draw: free, at or below a draw;
- the state has a losing exit and its value is a loss: free, at or below a loss;
- every other index: the survey's value (loss, draw or win).

The cursed wins and blessed losses of the fifty-move rule need the DTZ counted to the next zeroing move in Syzygy's convention [loop 2b, item 4], which is to be settled.

**C. Build the DTZ array, for the side the reference stores.** One symbol for each index:
- free: draws, illegal indices, and indices whose result is given by a capture;
- every win or loss that is not free: the survey's level converted to Syzygy's DTZ unit by the convention, then mapped to a symbol by the reference's own map for that WDL class, which ranks the values by frequency.

The convention by which the survey's loss level differs from Syzygy's is to be settled before this step counts [loop 2b, status]. The frequency threshold for filling short runs of free entries is set from the table as Syzygy's generator sets it.

**D. Checks. No variant is measured until these hold.**
1. **Agreement.** At every entry that is not free, the survey's symbol equals the symbol stored in the reference, decoded by index. A difference stops the application, as it is a difference of content or convention.
2. **The instrument.** The reference's own stored array, decoded in full and fed to the instrument with the same parameters (block-size cap, minimum pair frequency), reproduces the reference's size. If it does not, the parameters are not those of this table.
3. **The survey's table.** The arrays of B and C, fed to the instrument in the reference's order, give the size to compare with the reference. This is the test of [loop 2b].

**E. Variants.** Each is a rule for building the array, fed to the instrument under the same checks. They are the questions of [storage form 5, item 1] written as measurements.
1. **The treatment of free entries.** The classes of B and C; every free entry set to one default value; capture-given entries kept as stored entries; no entry free.
2. **The index order.** The reference's order; the other orders of the same index digits; the survey's own numbering.
3. **The layering.** Each level of the flood as an array of its own; the cumulative array after each level; the merged array.
4. **The joint file.** One array holding the kind and the level together, with the same free entries, against the reference's pair of files. This is a format the compressor can write and Syzygy's reader can decode, and it is not an existing Syzygy format. Its decoding is checked against the array on every entry that is not free.

**F. What is recorded for each application.** The format is below, and no value is given here.
- the ISB or set of ISBs, and the reference that covers it, with its size split into header and dictionary, index tables, and data;
- the number of indices, of legal board states, of free entries by class, and of resolved entries by level;
- for each variant: the file size with the same split, and the order and the parameters used;
- the result of each check in D.

---

## 4. What an application needs

- the reference file or files for the ISB, with the pairing stated (section 1, item 2);
- the survey's finished table for the ISB, with kind, level, exit flags and legality for each board state;
- a reader that decodes the reference's stored symbols by index and gives its header;
- the instrument, with the reference's parameters.

The scripts the session used are scratch and are not part of this file.

---

## 5. What the protocol does not cover

1. **The speed of a probe.** It measures stored size only. The reasoning for the split between the WDL and the DTZ (the WDL probed in the search, the DTZ at the root) is about time, and no step here measures time.
2. **Syzygy's own search for the piece order.** It is not reproduced. The reference's order is read from its header, and other orders enter only as the variants of E.2.
3. **The working storage of the flood and the cost of regenerating the entries left out.** The protocol measures the stored table only. Those are separate terms [storage form 3].
4. **Whether iterative compression can feed the final compression without expanding the compressed form** [storage form 5, item 3]. The layering variants measure sizes and do not answer it.
5. **Table kinds the steps are written for and have not been exercised on.** Tables with cursed or blessed values, tables whose DTZ values need more than a byte, pawnful tables with a sub-table for each pawn file, and tables where the reference stores the DTZ for one side only. The procedure was followed on KRvK and KRvKR.
6. **Whether any result transfers from one ISB to another.** That is what applying the protocol across ISBs is for. The file claims none.

---

## 6. Provenance

Written on 14 December 2026 by the session, at the designer's direction, as the procedure it followed on KRvK and KRvKR that day, from his request at 13:27 for a document in its own modular file that detailed the process in an ISB-agnostic form, and his reply at 13:29 that an ISB is not defined in terms of a piece combination and that the reference files are to be obtained. The test it writes down is the open requirement of [loop 33] as section 2b states it. The unit follows [loop 2b, item 3]. No other file was changed, and no onboarding or index file points to this one yet. It is the session's compilation, offered for his correction.
