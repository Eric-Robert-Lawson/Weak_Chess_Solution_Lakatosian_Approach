# F Goal: The Agnostic ISB Generator (Exits from an ISB's Irreversible Conditions)

**Status.** Written on 12 December 2026, at the designer's direction, as a document that branches from `boundary_board_states_f_p_survey_operating_loop.md` (statement 34), which holds the loop in which the generator is the one real requirement (statement 11, open item 1 of its section 3a). It is the session's compilation from the designer's statements of that day, kept close to his words and offered for his correction. It adds no statement of the designer's beyond those in section 1, changes no other file, adds no primitive and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. Nothing described here has been built beyond what section 4 names.

**Scope: one composition's generator, not the program.** The generator is the survey composition's, and Syzygy's is another [goals general 33, 35].

**How to read it.** Square brackets give where a line comes from: `[chaining n]` and `[goals general n]` are statements of those files, `[identity §n]` is `boundary_board_states_f_p_survey_boundary_identity.md`, `[catalog §n]` is `boundary_board_state_primitive_catalog.md`, `[loop n]` is the operating loop file. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. Section 1 is the designer's. Section 2 is the session's reading. Section 3 is the check. Section 4 says what exists, and section 5 what is open.

---

## 1. The designer's statements (12 December 2026)

1. **The next step is the logic of the generator.** (17:33 and 17:38) What has to be derived is, for a given condition of an ISB, the first principles logic that produces its exits. The logic can always be adjusted if a more optimal method is derived, and the composition is unchanged [loop, step 3].
2. **An ISB is defined by its irreversibility metrics.** (17:45) Pawn placement, castling and the other metric conditions define it, and these may also scope which other pieces must exist in it. A move that alters an irreversible condition is an exit in itself, and these conditions inform the navigation between ISBs.
3. **The exits are a combinatorial count.** (17:45) The exits are a count of all possible irreversible moves, captures included, by the logic of the metric conditions [identity §3, §4].
4. **The terminal exit.** (17:45) A condition that is terminal for the game and can be reached within the ISB without a move that makes an irreversible change, or that affects an irreversible condition denoted as a metric condition. It is a second combinatorial problem, of finding the terminal conditions that do not depend on such a change [chaining 11].
5. **The problem is properly scoped.** (17:45) It is a clearly defined generator logic problem, and the work proceeds from this basis, in its own document.
6. **The draws that emerge from the survey remove the concern with dead positions and insufficient material.** (17:53) There is no concern for either, since a position from which no mate can be reached stays unresolved, and unresolved is a draw.
7. **The metric conditions are understood.** (17:57) En passant exists only on the next ply. A castling right defines specific placements of the rook and king, and a move that breaks them is an irreversible exit. Pawn placement is an anchoring point of irreversibility that defines the combinatorial logic of how a pawn moves or captures. These are in the documents, and none of them is unresolved.
8. **The value of an exit is not part of the generator's specification.** (18:01, 18:03) What an exit is worth comes from navigating and fetching between ISBs to resolve the dependencies, informed by WDL, for chaining and possibly the DTZ. That is a ledger and off-host matter. Information about an ISB that is worth saving and carrying forward is an open choice: it adds storage and saves time, a variable of the cost model [chaining 3, 26, 36]. It is a different matter from the specification of the agnostic exit generator.

---

## 2. The generator, as the session reads it

**What it takes and gives.** It takes an ISB, which is the pieces of each side (the bishops as `l` and `d`), the pawn placement and the metric conditions. For each board state of the ISB it gives each legal move as one of three: a move that stays inside the ISB, an exit to another ISB, or a terminal exit. Nothing is stored [loop 7]. The generator is agnostic when one logic serves every ISB from its conditions alone [loop 3].

**The exits to other ISBs** are the moves that carry a navigation event [identity §3]: a capture, a pawn move (a step, a capture, a promotion), the loss of a castling right, or the gain of en passant. A move can carry several events, and applying them to the name of the ISB gives the name of the destination [chaining 35; identity §3, note 9]. A move from an ISB with en passant always leaves it, since its ending has no code [identity §3, note 9]. What each event needs of the ISB is in [identity §3 and §4]. A move that changes none of (x,y,M) stays inside.

**The terminal exit is checkmate.** The side to move is in check with no legal move: a loss at level 0, the seed of the flood (`goals/flood/flood.cpp`). A side to move with no legal move and not in check has no loss to count, and the position is left unresolved, which is a draw.

**Dead positions and insufficient material need no handling** (statement 6). The flood resolves a position only through a route back to a mate, through the exits as well. A position that has none is never resolved, and that is a draw, whether it is dead, has too little material or is only drawn by optimal play. The survey does not tell these apart and does not have to. This relies on the exits being complete (section 3).

---

## 3. The soundness condition and its checks

**Completeness.** "Unresolved is a draw" is sound only if no exit is missed. A missed exit can turn a loss into a draw [loop, 3a item 1]. So a generator needs a completeness check before it is trusted.

**What can be checked against.** The session's reading, for correction:
- **Pawnless ISBs.** The flood of the repo (`goals/flood/flood.cpp`) goes through every board state and move, so it is a reference for a generator that works from the conditions. The first test is the same exits on KRvK and KRvKR.
- **Events.** `check_boundary_events.py` plays random legal games and tests that the events of every legal move turn the boundary before into the boundary after. It checks the event side for pawns, castling and en passant.
- **ISBs with pawns.** A reference for the exits of a whole ISB is not yet chosen. One possibility is a small ISB with pawns, run by brute force, as the flood does for pawnless ones.

---

## 4. What exists

The generator of `goals/flood/flood.cpp` is a placeholder. It goes through every board state and every move for pawnless ISBs, and it does not produce exits from the conditions of the ISB. The events and their needs are written, with a check by random games [identity §3, §4]. No generator from the conditions of an ISB has been built.

---

## 5. Open

1. **The procedure.** The logic of each metric condition is specified [identity §3, §4; chaining 18, 19, 21; landscape §2 item 8]. What is open is the procedure that, from an ISB's conditions, produces its exits and their destinations without going through every board state and move. This is statement 1.
2. **The reference for completeness** on ISBs with pawns (section 3).
3. **The representation of an ISB's identity** the generator takes and gives, an open front of [identity §5].
4. **Efficiency.** Any better method can replace the logic (statement 1).
5. **What is saved about an ISB and carried forward** is a cost model variable (statement 8).

---

## 6. Provenance

Written on 12 December 2026 by the session, at the designer's direction, from his statements of that day (17:33 to 18:03), and from the identity, landscape, chaining and catalog files and the operating loop file as cited. Section 2 and section 3 are the session's reading. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
