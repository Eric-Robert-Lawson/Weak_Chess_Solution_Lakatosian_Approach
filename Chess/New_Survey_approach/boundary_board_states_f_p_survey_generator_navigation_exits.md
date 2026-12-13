# F Goal: The Navigation Exits of the Agnostic ISB Generator (Fitting the 522 Events to an ISB)

**Status.** Written on 13 December 2026, at the designer's direction, as a child of `boundary_board_states_f_p_survey_generator.md` (the generator file), which holds the generator as a whole and names this front. It takes from the generator file the definition of the set of events and the navigation front. It is the session's compilation from the designer's statements, kept close to his words and offered for his correction. It adds no statement of the designer's beyond those in section 1, changes no other file, adds no primitive and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. Nothing described here has been built beyond what section 4 names.

**Scope: one front of one composition's generator.** The navigation exits apply whichever terminal exit is chosen, so this file does not depend on that choice [generator 10, 13]. The generator is the survey composition's, and Syzygy's is another [goals general 33, 35].

**How to read it.** Square brackets give where a line comes from: `[generator n]` is a statement of the generator file and `[generator §n]` a section of it, `[chaining n]` and `[goals general n]` are statements of those files, `[identity §n]` is `boundary_board_states_f_p_survey_boundary_identity.md`, `[landscape §n]` is the boundary landscape file, `[catalog §n]` is `boundary_board_state_primitive_catalog.md`, and `[loop n]` is the operating loop file. "The session" is the AI session that compiled this file, and "the designer" is the owner of the program. Section 1 is the designer's. Section 2 defines the set of events. Section 3 is the session's reading of the front. Section 4 is the check, section 5 what is open.

---

## 1. The designer's statements (12 and 13 December 2026)

Statement numbers are those of the generator file. Statements 17 to 23 are new. The overlap point of 15:33 is in statement 11. Read with statements 2, 7, 9, 12, 15 and 16 of the generator file, which stay there because they define the ISB and the two fronts.

3. **The exits are a combinatorial count.** (17:45) The exits are a count of all possible irreversible moves, captures included, by the logic of the metric conditions [identity §3, §4].
11. **Events combine into one event.** (13 December, 14:16 and 15:33) A combination of navigation events can be composed into one event, as a capture by a pawn is a pawn move and a capture. The combination bears on the navigation of the ISB through the single resulting event. The 522 events are a legend of the classification of navigation exit events that come out of the exit generator logic. (15:33) Classes may overlap, and the navigation of overlapping events in one move is treated differently from the same events not in composition: a move not in composition is a singular event, and a composition is a compositional move. It is therefore not 522 possibilities, since a composition of those events also produces another navigation exit that is discrete and unique in itself.
17. **First the class of events that can apply, then the fitting.** (13 December, 15:04) Not every navigational event needs to be calculated at once within the logic at first, and that is where the fitting problem comes in. First the full class of navigational exit events that can apply to the defined ISB has to be understood. From that list of possible events, the combinatorial fitting of the exits that enumerate the full landscape of the defined ISB follows. It can be worked out logically from first principles, from the finite list and the logic that determines whether each event applies. A test on a specific class, such as a pawnless one, is premature, consumes resources and is not to be run now.
18. **Releasing a metric condition, and the modular application of each class.** (13 December, 15:04) Irreversible moves that affect metric conditions include quiet moves, such as a rook leaving its corner or a king move while castling rights are held. The release of a metric condition makes the variance of the piece defined and baked into the definition of the ISB, and it bears on the calculation and enumeration of the navigational exit events. Each class from the list is applied to the defined ISB, modularly, resolving each exit event and each combination of events that converge into one event: a pawn move together with a capture is two navigational exit events that lead to a different ISB than the pawn move alone, or the same capture of a different piece. The variance the fitting solves for is defined explicitly by each piece logic combination and each possible event attributed to that piece. This resolves the loop to full piece consideration for the combinatorial fitting problem: the classes are derivable from the definition of the specified ISB, and the fitting is applied modularly across the full potential of its navigational exits.
19. **The exhaustive classes make the enumeration of the navigation exits exhaustive, and the per-event logic is next.** (13 December, 15:13) The exhaustive identification of the classes from the exhaustive navigational exit events is what ensures the exhaustive calculation of the navigation exits. It is a combinatorial problem in itself, since two exit events at one time can change what the ISB navigates to, a different ISB, and each class constraint enumerates precise exit conditions that the flooding operation works back to front from. The high level approach is explicitly defined, and it minimizes the problem space to a smaller defined one: the enumeration of the navigational exit event classes and their fitting to a defined ISB, then the enumeration of each possible exit for the operation. Work remains to link the logic of each event explicitly, since the complexity and composition of the metric conditions inform the fitting problem itself. With the pieces defined exhaustively as to how irreversible conditions affect them, and the variance that goes with the condition applied or not applied, the next front is to compose the logic of each navigation event explicitly, which defines the combinatorial fitting problem of each modular consideration.
21. **The 522 events compact the landscape, and the generating set is to be preserved.** (13 December, 15:30 and 15:33) The 522 events reduce a landscape of about 10^21 classes of ISBs to a finite table. It is a first principles generative table of the periodic table kind, which emerged from calculations of the composition of correctly fitted integrated specifications, and it is the designer's extension of Syzygy to accommodate metric conditions. The 10^21 counts the classes of ISBs, not the board states or the exits of each, which make the number far larger. So the classes of the landscape are identified in full, and the modular class considerations are fitted systematically, with the sum of the modular parts composing the full landscape. This is the resolution of the agnostic generalized exit generator logic for navigation exits, and the understanding of the landscape as generated by the events is to be preserved for the closure of the approach.
22. **The table is complete; composed fitting comes first when it is applied.** (13 December, 15:42) The impact of the composition of modular events does not change because they are composed. They are the joint compatible modular states that narrow the scope of what emerges, and they are priority bound in ordering, so that composed events do not enumerate duplicate events and describe the same move as discrete events when it is to be considered one move under the composition. Doing the composed fitting first allows a non-composed event search not to mistake a move that is a composition of several events. The combinatorial composition of the modular parts does not need to be considered explicitly: the impact of each modular part is discrete, and under composition the discrete parts narrow the scope of the configurations that are possible in a given ISB. Nothing is missing from the table, which is exhaustive in defining the class modular compositional components. What may be missing, from the documents' understanding, is how the table is applied to generate the exits. If the generator takes the categorization and enumeration with respect to composition in this way, it requires no additional table rows, only a consideration of how the table is used.
23. **The priority order is the size of the composition, and only joint compatible events compose.** (13 December, 15:48) A composition ABC is done before AB, AC and BC, and ABC, AB and AC before A, and ABC, BC and AB before B. An exit found for C before ABC, AC and BC may find what is in fact a compositional exit event of one of them. The viability of a composition depends on which navigation exit metric condition applies to which pieces and how the exits are affected by those event conditions. Events that are not joint compatible give zero possible outcomes in composition, for example a pawn en passant condition and an irreversible metric condition that depends on castling rights, so considering the events that share that modular consideration reveals nothing. A capture and a pawn position change are joint compatible. If the pawn position change is not considered in composition when classifying, the move is classified as a capture alone. It is two event dependent classifications that share a move, A, B and AB, where A is the capture and B the pawn position.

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

**The landscape is generated by the events** (the session's reading, for correction; statement 21). An ISB is an anchor plus a composition of navigation events [identity §1, statement 8]. The events are a finite set of operators, each irreversible, so no chain of exits returns to an ISB and the landscape is a directed graph with no cycles [identity §6, note 9]. Routes that reach the same conditions meet at one ISB [landscape §2 item 5]. The landscape is therefore the set of ISBs reachable from an anchor by the 522 operators and their compositions. It is generated and not stored, and the identity file's ceiling for it is about 7.7 x 10^21, or 73 bits to number [identity §6, note 4]. The exits of an ISB are the images of its moves under the events: a connection is the events of one move together with the child [landscape §2 items 2 and 10], so an exit is a composition of events as often as it is a single event (statement 11). Each class of the list is a module (statement 20), and the sum of the modules composes the landscape (statement 21).

**Two steps** (statements 17 and 18). First, the class of navigation events that can apply to the defined ISB: from its definition, with the finite set and each event's needs (section 2). Not every event is calculated at once. Second, the fitting: each class on that list is applied to the ISB, modularly, resolving each exit event and the combinations of events that converge into one, by piece logic combination. The variance the fitting solves for is defined by the event and the piece it is attributed to.

**The fitting** (the session's reading, for correction):
- The composed fitting comes first, the largest composition before the smaller ones, so that a move that is a composition is not read as several discrete events (statements 22 and 23). Only joint compatible events compose. A move maps to the events it carries, which may be none. Combinations are one event for the navigation: a pawn move with a capture leads to a different ISB than either alone (section 2, "One move can carry several events"). The destination is the ISB named by applying the events to the name of the ISB [chaining 35]. A move from an ISB with en passant always leaves it, since its ending has no code [identity §3, note 9].
- Quiet moves can be exits. A rook leaving its corner, or a king move, while the castling right is held, releases a metric condition with no capture or pawn move (statement 18). The release defines the variance of the piece and is baked into the definition of the destination ISB, so it changes what is enumerated there.
- Which board states carry an event depends on the placement of the free pieces. For example a pawn step needs its square empty of any piece, and a rook captured on its corner carries the castling event with the capture.
- The count of the event classes an ISB allows follows from its definition and needs no board state. The enumeration of board states per class is the part that touches placement.

---

## 4. The check

**Events.** `check_boundary_events.py` plays random legal games and tests that the events of every legal move turn the boundary before into the boundary after. It checks the event table for pawns, castling and en passant.

**Pawnless ISBs.** The flood of the repo (`goals/flood/flood.cpp`) goes through every board state and move, so it is a reference for a generator that works from the conditions. A test on a specific class such as this one is premature and is not to be run now (statement 17).

**ISBs with pawns.** A reference for the exits of a whole ISB is not yet chosen. One possibility is a small ISB with pawns, run by brute force, as the flood does for pawnless ones.

---

## 5. Open

1. **The logic of each navigation event,** composed explicitly (statement 19), in the navigation event logic file: for each event and the piece it is attributed to, how it fits an ISB with the metric condition applied and not applied, and how events combine into one. From these, the event classes an ISB allows and the board states of each class, without going through every board state and move [generator 12].
2. **The reference for completeness** on ISBs with pawns (section 4). A missed exit can turn a loss into a draw [loop, 3a item 1].
3. **The representation of an ISB's identity** the generator takes and gives, an open front of [identity §5].
4. **Efficiency.** Any better method can replace the logic [generator 1].

---

## 6. Provenance

Written on 13 December 2026 by the session, at the designer's direction, from the statements of the generator file that concern the navigation front (3, 11, and, by pointer, 7, 9, 12, 15 and 16), and from his statements at 15:04, 15:13, 15:30, 15:33, 15:42 and 15:48 (17 to 23), and from [identity §3, §4], the landscape, chaining and catalog files and the operating loop file as cited. The set of events (section 2) was moved here from the generator file, where it stood as section 2a, with the tables unchanged. Section 3 is the session's reading. No other file was changed, and no onboarding or index file points to this one yet. It is offered for his correction.
