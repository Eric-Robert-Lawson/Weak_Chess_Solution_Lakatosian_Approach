# F Goal: The Agnostic ISB Generator (Exits from an ISB's Irreversible Conditions)

**Status.** Written on 12 December 2026 and extended on 13 December, at the designer's direction, as a document that branches from `boundary_board_states_f_p_survey_operating_loop.md` (statement 34), which holds the loop in which the generator is the one real requirement (statement 11, open item 1 of its section 3a). The two open fronts it defines are held in two child files: `boundary_board_states_f_p_survey_generator_navigation_exits.md` and `boundary_board_states_f_p_survey_generator_terminal_exits.md`; the navigation exits file has a child for the logic of each event, `boundary_board_states_f_p_survey_generator_navigation_event_logic.md`. It is the session's compilation from the designer's statements, kept close to his words and offered for his correction. It adds no statement of the designer's beyond those in section 1, changes no other file, adds no primitive and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. Nothing described here has been built beyond what section 3 names.

**Scope: one composition's generator, not the program.** The generator is the survey composition's, and Syzygy's is another [goals general 33, 35].

**How to read it.** Square brackets give where a line comes from: `[chaining n]` and `[goals general n]` are statements of those files, `[identity §n]` is `boundary_board_states_f_p_survey_boundary_identity.md`, `[loop n]` is the operating loop file. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. Section 1 is the designer's. Statements that belong to one front are in that front's file, with their numbers kept and a line here. Section 2 is the session's reading of the whole generator and the split. Section 3 says what exists, section 4 what is open.

---

## 1. The designer's statements (12 and 13 December 2026)

1. **The next step is the logic of the generator.** (17:33 and 17:38) What has to be derived is, for a given condition of an ISB, the first principles logic that produces its exits. The logic can always be adjusted if a more optimal method is derived, and the composition is unchanged [loop, step 3].
2. **An ISB is defined by its irreversibility metrics.** (17:45) Pawn placement, castling and the other metric conditions define it, and these may also scope which other pieces must exist in it. A move that alters an irreversible condition is an exit in itself, and these conditions inform the navigation between ISBs.
3. **The exits are a combinatorial count.** (in the navigation exits file)
4. **The terminal exit.** (in the terminal exits file)
5. **The problem is properly scoped.** (17:45) It is a clearly defined generator logic problem, and the work proceeds from this basis, in its own document.
6. **The draws that emerge from the survey remove the concern with dead positions and insufficient material.** (in the terminal exits file)
7. **The metric conditions are understood.** (17:57) En passant exists only on the next ply. A castling right defines specific placements of the rook and king, and a move that breaks them is an irreversible exit. Pawn placement is an anchoring point of irreversibility that defines the combinatorial logic of how a pawn moves or captures. These are in the documents, and none of them is unresolved.
8. **The value of an exit is not part of the generator's specification.** (18:01, 18:03) What an exit is worth comes from navigating and fetching between ISBs to resolve the dependencies, informed by WDL, for chaining and possibly the DTZ. That is a ledger and off-host matter. Information about an ISB that is worth saving and carrying forward is an open choice: it adds storage and saves time, a variable of the cost model [chaining 3, 26, 36]. It is a different matter from the specification of the agnostic exit generator.
9. **The 522 events are the basis of the generator's logic.** (13 December, 13:59) The finite set of 522 navigation events, the exits of an ISB as a class from the full landscape analysis, is extremely important for the generator logic. It is defined in the navigation exits file, and the generator logic is composed from it agnostically.
10. **The terminal exit is checkmate, by choice, and this document is about the choice region.** (in the terminal exits file)
11. **Events combine into one event.** (in the navigation exits file)
12. **What the logic is, given a specified ISB.** (13 December, 14:16) The terminal exits are the checkmates reachable within the ISB without meeting a navigation exit event. The navigation exits are a combinatorial fitting problem, calculated from the constraint of the defined ISB: link each event to the constraint, and enumerate the board states that arise in each class, given the finite set of events and what applies to the ISB. This is the generalized, agnostic and calculable space for the exit generator logic, and it is an open front, a well defined problem space for compositions of integrated specifications to generate the exits of any ISB. Adding the draw conditions would add to the terminal exits the generator produces, and the difference in cost model between the approaches and in scale would show. For now the work uses the reduction that one terminal condition gives. The cost of the navigation exits is always present and follows from the defined ISB.
13. **Why the terminal exit is only checkmate: a deliberate cost model choice.** (in the terminal exits file)
14. **Draw logic at closure removes a downstream dependency.** (in the terminal exits file)
15. **Which pieces carry an irreversible condition.** (13 December, 14:43, queen added at 14:45) A knight and a queen are decoupled from any irreversible metric condition, so their placement is agnostic in any ISB. A king and the rooks are tied to the castling condition: while it applies, the king is in a defined position and one or both rooks are defined, as the state of the condition and the pieces that define the ISB say; once it no longer applies, their placement is agnostic. A bishop is defined by the colour of square it can reach, and otherwise it is placed agnostically within that constraint. The pawns carry the rest: every pawn move is irreversible, a diagonal move depends on the capture of a piece, there is promotion, the two-square step depends on rank and colour, and en passant applies only on the next ply. The 522 events define the whole combinatorial space of what separates the reach of a terminal exit from that of a navigation exit. The designer may have missed some navigational events that link to pieces.
16. **What defines an ISB, and the two problem fronts.** (13 December, 14:43) A specified ISB is a full definition of the metric conditions that apply to it, where the absence of a metric condition mattering gives the variance of the reversible moves. The terminal exits are the classes of mating nets that can be reached given the ISB's irreversible metric conditions, with every board state that comes from each class enumerated, emerging from the variance of the pieces that are not bound by the irreversibility constraint. The navigation exits are a count of the full event class navigations that come out of the definition, which gives the full reach of the ISB by navigation exits. These are two distinct problem spaces, and they are complementary since both emerge from the same rules of irreversibility.
17. **First the class of events that can apply, then the fitting** (in the navigation exits file)
18. **Releasing a metric condition, and the modular application of each class** (in the navigation exits file)
19. **The exhaustive classes make the enumeration of the navigation exits exhaustive, and the per-event logic is next** (in the navigation exits file)
20. **Each event is a module, applied to an agnostic piece approach on a defined xvy and ISB** (in the navigation event logic file)
21. **The 522 events compact the landscape, and the generating set is to be preserved** (in the navigation exits file)
22. **The table is complete; composed fitting comes first when it is applied** (in the navigation exits file)
23. **The priority order is the size of the composition, and only joint compatible events compose** (in the navigation exits file)
24. **The completeness reference is redundant, and what is open is small** (in the navigation exits file)
25. **The exit classes are keyed by composition, and the duplicate landings are information** (in the navigation exits file)
26. **The piece conditions are part of the fitting, and the fitting works on every ISB** (in the navigation exits file)
27. **The approach has reached closure in logic, as viable.** (13 December, 16:40 and 16:43) The combinatorial problem is defined in agnostic form for any given ISB, as deployable logic: given a finite set of event classes, it fits the defined ISB and enumerates each individual example that can emerge from a class, so that back to front flooding can be applied as an operation. This is the closure of the approach's logic. It is not the closure of the code or of the approach used to generate the exits; it is that the approach has reached closure as being viable. The cost model is not Syzygy's: the off-host storage, the generator logic and the ledger, as detailed in the operating loop file, change the local storage limitation that Syzygy has.
28. **The Links column and the 522 events stand until a counterexample, and a change must account for its impact** (in the navigation event logic file)
38. **The two fronts split the problem space, and that is a property of the composition.** (13 December, 19:40 and 19:46) The 522 events compress the navigation between about 10^21 different ISBs. The other front works within the definition of one chosen ISB, on the complementary problem space. Together they compose the agnostic composition of the entire problem space of chess, which has about 10^44 positions, and the two coverage spaces split it relatively evenly. This is a higher level architectural finding. It is not specific to checkmate terminal exits or to draw terminal exits, and holds for both. It is a property of the composition of the integrated specifications, emergent from the split into two fronts regardless of the approach and the specifications.
44. **The closure of both fronts stands unless a counterexample or a more optimal understanding of the established approaches emerges.** (13 December, 20:30) This is the same condition for the navigation exits and for the terminal exits.

---

## 2. The generator and its two fronts, as the session reads it

**What it takes and gives.** It takes an ISB, which is the pieces of each side (the bishops as `l` and `d`), the pawn placement and the metric conditions. For each board state of the ISB it gives each legal move as one of three: a move that stays inside the ISB, an exit to another ISB, or a terminal exit. Nothing is stored [loop 7]. The generator is agnostic when one logic serves every ISB from its conditions alone [loop 3]. A move that changes none of (x, y, M) stays inside.

**The two fronts** (statements 12 and 16). The navigation exits are the moves that carry one of the 522 events, and the front is the fitting of the events to an ISB's constraint; it is in the navigation exits file, which also defines the set of events. The terminal exits are the checkmates reachable inside the ISB, and the front is the classes of mating nets; it is in the terminal exits file. They are distinct problem spaces and complementary, since both come from the same rules of irreversibility.

**The split in numbers** (the session's arithmetic, for correction; statement 38). The published count of legal positions is about 4.8×10^44 [identity §6 note 7], and the ceiling on the number of ISBs is 7.7×10^21 [identity §6 note 4]. Their ratio is about 6×10^22 board states per ISB on average, so the two fronts divide the 44 orders of magnitude at about 21 and 23. The ceiling counts ISBs that chess cannot reach, the two counts are not made alike [identity §6 note 7], and the average hides a very uneven spread.

**The terminal exit is a modular choice, and its cost model balance is here.** For now the terminal exit is checkmate alone (statement 10). The choice region found this way is an underestimate, and adding draw conditions as terminal exits only extends it, so adding them is a cost model composition (statement 13). A discovered region can be extended with the draw logic, and where that completes a closure, a downstream dependency is removed (statement 14). The general generator stays cheap by this choice, and the cost of draw logic falls on the regions found. The definition of the choice is in the terminal exits file, and a document for the draw conditions can be formed beside it. The navigation exits file applies whichever terminal choice is made.

**The soundness condition.** "Unresolved is a draw" is sound only if no exit is missed [loop, 3a item 1]. The exits are complete when the table is applied as stated, since the 522 events were checked exhaustively against the rule set of chess and that certification carries forward to the modular composition (statement 24).

---

## 3. What exists

The generator of `goals/flood/flood.cpp` is a placeholder. It goes through every board state and every move for pawnless ISBs, and it does not produce exits from the conditions of the ISB. The events and their needs are written, with a check by random games [identity §3, §4]. No generator from the conditions of an ISB has been built.

---

## 4. To write, and what is open

1. **To write: the logic of each navigation event** (the navigation event logic file). The terminal front has reached closure (the terminal exits file).
2. **Open: the representation of an ISB's identity** the generator takes and gives, for storage, to discover the optimal answer [identity §5].
3. **Open on purpose: what is saved about an ISB and carried forward** (statement 8).

---

## 5. Provenance

Written on 12 December 2026 by the session, at the designer's direction, from his statements of that day (17:33 to 18:03), and extended on 13 December from his statements at 13:59, 14:16, 14:21, 14:25, 14:43, 14:45, 15:04, 15:13, 15:21, 15:30, 15:33, 15:42, 15:48, 16:05, 16:30, 16:36, 16:38, 16:40, 16:43, 17:12, 19:40, 19:46 and 20:30, and from the identity, landscape, chaining and catalog files and the operating loop file as cited. On 13 December the set of events and the statements of each front were moved to the two child files, with their text and numbers unchanged. Section 2 is the session's reading. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
