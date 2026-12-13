# F Goal: The Navigation Event Logic (Each Event as a Module that Fits a Defined ISB)

**Status.** Written on 13 December 2026, at the designer's direction, as a child of `boundary_board_states_f_p_survey_generator_navigation_exits.md` (the navigation exits file), which names the front this file works out. It is the session's compilation from the designer's statements, kept close to his words and offered for his correction. It adds no statement of the designer's beyond those in section 1, changes no other file, adds no primitive and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. This is a first version: the table of section 3 is built from [identity §3, §4] and the designer's statement 15, and the logic of each module, which is the designer's to define, has marked slots (section 4). Nothing described here has been built.

**Scope: one front of one composition's generator.** The logic here applies whichever terminal exit is chosen [generator 10, 13]. The generator is the survey composition's, and Syzygy's is another [goals general 33, 35].

**How to read it.** Square brackets give where a line comes from: `[generator n]` is a statement of the generator file, `[navigation §n]` a section of the navigation exits file, `[identity §n]` is `boundary_board_states_f_p_survey_boundary_identity.md`, `[chaining n]` and `[goals general n]` are statements of those files. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. Section 1 is the designer's. Section 2 is the frame. Section 3 is the table of modules, which is to be preserved. Section 4 is what each module has to state, and section 5 what is open.

---

## 1. The designer's statements (13 December 2026)

Statement numbers continue those of the generator file.

20. **Each event is a module, applied to an agnostic piece approach on a defined xvy and ISB.** (15:21) Since the 522 events are exhaustive, their effect for fitting can be defined for a given xvy (x and y are the piece combinations) and a properly defined ISB (the metric condition information, relative to the existing x and y piece sets). The event is applied to an agnostic piece approach working off the defined architecture of the xvy and the metric conditions that compose the ISB. Example: captures not involving pawns. For a pawnless x and y the captures are defined combinatorially by the removal of one of the pieces from each set, and every such removal is a possible navigation event, excluding the capture of a king. Where a pawn is involved, the capture of the pawn is on a defined board state, a capture with a pawn moves the pawn's position, and en passant can be involved. Each of those considerations points to another navigation exit module, and defining each in its modular class covers those nuances. The purpose of this document is to document these and to preserve the table that informs the rules for fitting combinatorially.
28. **The Links column and the 522 events stand until a counterexample, and a change must account for its impact.** (13 December, 17:12) The understanding of the Links column is open for change in relation to a counterexample, as are the 522 events. The 522 events are derived from the rule set, which has been verified many times, and they hold under the same condition. The results of coverage are linked to the exhaustive coverage of the 522 events, so any change to either must account for its impact on that coverage.

---

## 2. The frame

An ISB is (x, y, M): the piece sets x and y, and the metric conditions M [navigation §2]. A module takes a defined ISB and says, for its event class: whether the event applies, which board states carry it, what it changes, which ISB it leads to, and how the variance of the pieces changes with the metric condition applied or released [statements 17 to 19]. The modules link to each other where a move carries several events, and the links are part of the table. A move that carries several events is one exit, discrete from each event alone (statement 11), and the composed fitting comes first (statement 22).

---

## 3. The table of modules

The events are those of [navigation §2]. Rows follow its stages, and the counts total 522. The "Links" column is the joint compatibility: the modules whose events one move can carry together. Events that cannot be carried together, such as en passant becoming available and the loss of a castling right, give no composition (statement 23). "Piece" is the piece the event is attributed to. The columns "Applies when" and "Changes" are from [identity §3, §4]. "Links" are the modules that the same move also carries. This table is the session's arrangement, for correction.

| Module | Event | Count | Piece | Applies when (x, y, M) | Changes | Links |
|---|---|---|---|---|---|---|
| A | A piece is captured | 10 | queen, `l`, `d`, knight, rook, of each colour; never a king | a piece of that colour and kind is in the set | one fewer of that kind | D when a pawn captures, G when it captures and promotes; H when the captured rook is on its corner with the right held, when the capturing piece is a king holding a right, or a rook leaving its corner while its right is held |
| B | A pawn is captured on its square | 96 | the pawn | that pawn on that square (pawn placement is in M) | the pawn leaves the placement | D when a pawn captures, en passant included; H when the capturing piece is a king holding a right, or a rook leaving its corner while its right is held |
| C | A pawn arrives by a step (a two-square step is two events) | 80 | the pawn | its pawn on the square behind, and no pawn on the square | the pawn is one rank on | E when a two-square step leaves an enemy pawn beside |
| D | A pawn moves by capturing | 140 | the pawn | its pawn on the first square, and an enemy man to take | one rank on and one file over; carries a capture event (A or B) | A or B, the capture it carries |
| E | En passant becomes available | 16 | the pawn that stepped | a two-square step that leaves an enemy pawn beside the square reached | the condition holds for one ply; any move from it leaves it | C, the two-square step that makes it |
| F | Promotion by a step | 64 | the pawn | its pawn on the square behind | the pawn is gone and a piece is added (queen, rook, knight or bishop; the square decides `l` or `d`) | none |
| G | Promotion by capturing | 112 | the pawn | its pawn on the first square, and an enemy piece to take | as F, with a capture event | A, and H when the captured rook is on its corner with the right held |
| H | A castling right is lost | 4 | the king, or the rook on that corner | the right is held | the right is gone | A, B or G when the move captures; H again when one king move loses both rights of that colour. It arises from a king move, a rook leaving its corner or a rook captured on its corner |

**Moves that carry several events** [identity §3] stay as in the navigation exits file, section 2. The destination is the ISB named by applying all of them.

**What each piece is bound by, and what releases it** (statement 15, from the generator file):

| Piece | Bound by | While bound | Once released |
|---|---|---|---|
| Knight | nothing | free | free |
| Queen | nothing | free | free |
| Bishop | its square colour (`l` or `d`) | free on squares of its colour | the same |
| Rook | the castling right on its corner | at its corner | free |
| King | the castling rights | at its home square | free |
| Pawn | its placement | at its square, and each move is a new ISB | not released |

---

## 4. What each module has to state

For each module of section 3 the designer's logic is to be written. The slots, in the same order:

1. **The test of whether the event applies** to a defined (x, y, M).
2. **The realisations:** which mover, from which square, to which square, with which victim, produce the event.
3. **The variance:** which pieces are fixed and which are free, with the metric condition applied and with it released.
4. **The combinations** with other modules, the single event that results, and the priority order, the largest composition first (statements 22 and 23).
5. **The destination:** the ISB named by applying the events.

**Module A, for a pawnless x and y** (statement 20), as the designer gave it. Each capture event is the removal of one kind from x or from y. Every such removal is a possible event, and a king is never removed. The other slots are not yet written.

Modules B to H: slots 1 to 5 not yet written.

---

## 5. To write, and what is not open

1. **To write: the logic of each module,** slots 1 to 5 of section 4, for A (beyond the pawnless case) and for B to H. This is the next front of [navigation §5, item 1], and it can be worked out from the table.

**Not open:** how the table is applied where one move carries several events (the composed fitting first, the largest composition before the smaller ones, without duplicate events: statements 22 and 23), and the completeness of the exits (statement 24). The table needs no further rows.

---

## 6. Provenance

Written on 13 December 2026 by the session, at the designer's direction, from his statements at 15:21, 15:48, 16:05 and 17:12 (20, 23, 24 and 28), the generator file's statements 15 to 19, and [identity §3, §4]. Section 3 is the session's arrangement of what those files hold, with no event or rule added. No other file was changed, and no onboarding or index file points to this one yet. The Links column was corrected on 13 December at his direction, against a test of about 13 million legal moves in which the events one move carries together were recorded. It is offered for his correction.
