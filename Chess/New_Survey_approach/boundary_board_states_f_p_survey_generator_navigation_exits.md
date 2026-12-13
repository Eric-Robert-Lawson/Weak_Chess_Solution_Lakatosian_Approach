# F Goal: The Navigation Exits of the Agnostic ISB Generator (Fitting the 522 Events to an ISB)

**Status.** Written on 13 December 2026, at the designer's direction, as a child of `boundary_board_states_f_p_survey_generator.md` (the generator file), which holds the generator as a whole and names this front. It takes from the generator file the definition of the set of events and the navigation front. It is the session's compilation from the designer's statements, kept close to his words and offered for his correction. It adds no statement of the designer's beyond those in section 1, changes no other file, adds no primitive and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. Nothing described here has been built beyond what section 4 names.

**Scope: one front of one composition's generator.** The navigation exits apply whichever terminal exit is chosen, so this file does not depend on that choice [generator 10, 13]. The generator is the survey composition's, and Syzygy's is another [goals general 33, 35].

**How to read it.** Square brackets give where a line comes from: `[generator n]` is a statement of the generator file and `[generator §n]` a section of it, `[chaining n]` and `[goals general n]` are statements of those files, `[identity §n]` is `boundary_board_states_f_p_survey_boundary_identity.md`, `[landscape §n]` is the boundary landscape file, `[catalog §n]` is `boundary_board_state_primitive_catalog.md`, and `[loop n]` is the operating loop file. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. Section 1 is the designer's. Section 2 defines the set of events. Section 3 is the session's reading of the front. Section 4 is the check, section 5 what is open.

---

## 1. The designer's statements (12 and 13 December 2026)

Statement numbers are those of the generator file. Read with its statements 2, 7, 9, 12, 15 and 16, which stay there because they define the ISB and the two fronts.

3. **The exits are a combinatorial count.** (17:45) The exits are a count of all possible irreversible moves, captures included, by the logic of the metric conditions [identity §3, §4].
11. **Events combine into one event.** (13 December, 14:16) A combination of navigation events can be composed into one event, as a capture by a pawn is a pawn move and a capture. The combination bears on the navigation of the ISB through the single resulting event. The 522 events are a legend of the classification of navigation exit events that come out of the exit generator logic.

---

## 2. The set of events (522)

**Source.** [identity §3, §4], from the full landscape analysis. An ISB is (x, y, M): each side's pieces and the metric conditions that define it [chaining 17, 19]. A navigation event is an irreversible change to x, y or M [chaining 11, 18]. Turn order is not tracked [landscape §2 item 14]. The events are exhaustive over irreversibility (identity statement 11), backed by the clause by clause walk of the Laws of Chess in [catalog §11.5], and `check_boundary_events.py` checks on random games that the events of every legal move turn the boundary before into the boundary after. The written codes `epwa`, `=` and `xcr` are placeholders of the session's, for the designer to change.

| Stage | Event | Written | Needs | Changes | Count |
|---|---|---|---|---|---|
| 1 | A piece is captured | `xwq` `xbr` `xwl` `xwd` `xbn` | a piece of that colour and kind is there | one fewer of it | 10 |
| 2 | A pawn is captured on its square | `xbpc3` | that pawn on that square | the pawn is gone | 96 |
| 2 | A pawn arrives by a step | `wa3` `ba6` | its pawn on the square behind, and no pawn on the square | the pawn is one rank on | 80 |
| 2 | A pawn moves by capturing | `wb2xc3` | its pawn on the first square, and an enemy man to take | one rank on and one file over | 140 |
| 2 | En passant becomes available | `epwa` | a two-square step that leaves an enemy pawn beside the square reached | the condition holds for one ply | 16 |
| 3 | Promotion by a step | `wa8=q` | its pawn on the square behind | the pawn is gone, one piece is added | 64 |
| 3 | Promotion by capturing | `wb7xa8=q` | its pawn on the first square, and an enemy piece to take | the same, with a capture event | 112 |
| 3 | A castling right is lost | `xcrwks` `xcrwqs` `xcrbks` `xcrbqs` | the right is held | the right is gone | 4 |

Stage 1 has 10 events, stage 2 adds 332 and stage 3 adds 180, which is 522. The piece kinds are queen, light-squared bishop (`l`), dark-squared bishop (`d`), knight and rook, for each colour. Which piece makes a capture does not matter, unless it is a pawn. The promoted piece is a queen, rook, knight or bishop, and the square decides whether the bishop is `l` or `d`. A pawn that moves by capturing always carries one capture event with it. The ending of en passant has no code: it ends with the next move.

**One move can carry several events** [identity §3]:

| The move | Events |
|---|---|
| A two-square step | `wa3 wa4`, with `epwa` where it applies |
| A pawn captures a queen | `wb2xc3 xbq` |
| An en passant capture | `wb5xa6 xbpa5` |
| The first move of a king that holds both rights, castling included | `xcrwks xcrwqs` |
| A rook captures a rook, corner to corner, both rights held | `xbr xcrwks xcrbks` |
| A pawn captures a rook on its corner and promotes | `wb7xa8=q xbr xcrbqs` |

**What the identity records is what is there, not what brought it about.** An event says which castling right is gone, not which move removed it: a rook that leaves its corner, or is captured on it, carries that one, and a king move carries both. A king or rook that moves after the right is gone carries none. A promoted piece and an original of the same kind are counted alike.

**What is not an event.** A terminal condition ends the game inside the ISB and leads to no other. A move that changes nothing in (x, y, M) stays in the ISB.

**What the ISB fixes of the pieces** (the designer's statement 15, in the generator file). A knight and a queen are free in any ISB. A bishop is bound only to its square colour. The king and the rooks are bound while the castling condition applies, and free after. The pawns carry every other condition.

---

## 3. The front, as the session reads it

**The problem.** Given a specified ISB, link each event of the set to the ISB's constraint, and enumerate the board states that arise in each event class [generator 12]. It is a counting problem that comes out of the metric conditions that define the ISB [generator 16].

**The fitting** (the session's reading, for correction):
- An event applies to an ISB when its needs hold there (section 2).
- In a board state, a legal move maps to the events it carries, which may be none. The destination is the ISB named by applying those events to the name of the ISB [chaining 35]. A move from an ISB with en passant always leaves it, since its ending has no code [identity §3, note 9].
- Which board states carry an event depends on the placement of the free pieces. For example a pawn step needs its square empty of any piece, and a rook that leaves its corner, or is captured on it, carries the castling event with it.
- The count of the event classes an ISB allows follows from its definition and needs no board state. The enumeration of board states per class is the part that touches placement.

---

## 4. The check

**Events.** `check_boundary_events.py` plays random legal games and tests that the events of every legal move turn the boundary before into the boundary after. It checks the event table for pawns, castling and en passant.

**Pawnless ISBs.** The flood of the repo (`goals/flood/flood.cpp`) goes through every board state and move, so it is a reference for a generator that works from the conditions. For a pawnless ISB the events are the 10 piece captures. The first test is the same exits on KRvK and KRvKR.

**ISBs with pawns.** A reference for the exits of a whole ISB is not yet chosen. One possibility is a small ISB with pawns, run by brute force, as the flood does for pawnless ones.

---

## 5. Open

1. **The fitting procedure:** from an ISB's conditions, the event classes it allows and the board states of each class, without going through every board state and move [generator 12].
2. **The reference for completeness** on ISBs with pawns (section 4). A missed exit can turn a loss into a draw [loop, 3a item 1].
3. **The representation of an ISB's identity** the generator takes and gives, an open front of [identity §5].
4. **Efficiency.** Any better method can replace the logic [generator 1].

---

## 6. Provenance

Written on 13 December 2026 by the session, at the designer's direction, from the statements of the generator file that concern the navigation front (3, 11 and, by pointer, 7, 9, 12, 15 and 16), and from [identity §3, §4], the landscape, chaining and catalog files and the operating loop file as cited. The set of events (section 2) was moved here from the generator file, where it stood as section 2a, with the tables unchanged. Section 3 is the session's reading. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
