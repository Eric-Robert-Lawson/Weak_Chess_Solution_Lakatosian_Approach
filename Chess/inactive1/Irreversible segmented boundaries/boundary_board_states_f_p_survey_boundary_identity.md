# F Goal: Identifying an Irreversible Segmented Boundary from an Anchor Point

**Status.** Written on 6 December 2026, at the designer's direction, as a new file from the pivot point of the boundary landscape work. It is the session's compilation from the designer's statements in that conversation, kept close to his words and offered for his correction. It changes no other file, adds no primitive and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). It belongs to the protective belt. The landscape file (`boundary_board_states_f_p_survey_boundary_landscape.md`) stands as it is: the designer does not want to abandon that path entirely yet. Nothing described here has been built. Counts are the session's and are not statements of the designer's; `check_boundary_events.py`, kept beside this file, reproduces them. Revised the same day for statements 11 to 21. The two published figures in note 7 of section 6 are not counts of the session's.

**Scope: one composition's scheme, not the program.** Segmenting chess by irreversible boundaries is the survey composition's scheme. Syzygy is another composition, and nothing here is a requirement of every composition [goals general 33, 35].

**How to read it.** Square brackets give where a line comes from. `[chaining n]` and `[goals general n]` are statements of those files, `[landscape §n]` is the landscape file and `[catalog §n]` is `boundary_board_state_primitive_catalog.md`. Section 1 is the designer's. Section 2 restates the approach in short. Sections 3 and 4 list the navigation events and what each one needs. Section 5 says what is open. Section 6 holds the session's notes, kept apart.

---

## 1. The designer's statements (6 December 2026)

1. **The pivot.** The designer states that the way he was approaching the map is the problem, and that he wants to try a different approach from a new file at this point.
2. **Scale can work in our favour.** The designer states that the nodes of stage 2, about 10^21, emerge from compositions of navigation events, while the set of navigation events themselves is significantly smaller. The components of those compositions appear to be the best way to define the generation of the nodes: a composition of events is selected to arrive at the boundary being defined, by operations performed on a relative position that is already known.
3. **The anchor point can be any irreversible segmented boundary.** The designer states that the initial position is not required as the anchor. An anchor may be easier to state explicitly than to define from the initial position through chained events. His example: stating kvrk is more optimal than any route to it from the initial position.
4. **What this is for.** The designer states that it is no longer about the reachability and navigability of neighbouring boundaries in a map network. It is a systematic, variable identification of priors, with a general agnostic schema to calculate the identity from the way the boundary is identified.
5. **Use in play.** The designer states that the priors can be configured into the engine before play, so that the engine has access to a repository: it puts in the configuration it knows for a board state, and gets the matching identity of the priors configuration in storage, to fetch the priors, the generator and whatever else is needed to proceed.
6. **Where the identification comes from.** The designer states that the anchoring point can be identified from whatever optimal storage front composition of integrated specifications conveys the information needed to articulate the identification exhaustively.
7. **Direction.** The designer states that irreversible moves are irreversible, so navigation is directional on the basis of what an irreversible segmented boundary is. A castling right that has been given up cannot be navigated back to. A boundary that has the right in its metric conditions can be navigated from [chaining 21].
8. **The schematic.** The designer states that a boundary is defined by the identity of an anchor point plus navigation events. The anchor point is programmable: it is a way to express the information with the least amount of information required. His example of an anchor is `krvkr wpa2 bpa6 crwqs`. Navigation events can then be defined from there, to go beyond the anchor where that saves on storage.
9. **It is a front of integrated specification.** The designer states that the problem is to fit into the architecture the most optimal way to represent the information that composes the identity of the boundary from an anchor point and a composition of navigation events, whatever the best way of representing it is.
10. **What has to come first.** The designer states that this cannot be determined effectively without an exhaustive list of all possible navigation events, and of how those events depend on each other through the cadence of irreversible moves. His example: a white pawn on a file cannot reach the 6th rank unless it passes the 3rd, 4th and 5th. Once the events are understood as operations on an anchor point, the problem space seems much more compressed, with the architecture deliberately considered.
11. **The stage 3 events are exhaustive.** The designer states that, relative to the exhaustive rule set of chess regarding irreversibility, the navigation events for stage 3 are exhaustive. Approaching formally on that basis is a big step, to be stated in the documentation with something to back it up that does not take much documentation storage.
12. **The landscape can now be scoped.** The designer states that this is significant progress, which allows scoping, for instance, the combinatorial number of irreversible segmented boundaries that emerge from the initial position through the full landscape of the chess problem space.
13. **The open item.** The designer states that the open item is now whether the exhaustive list of navigation events can be leveraged to compose an approach to organizing the information, for instance the bits that distinguish each irreversible segmented boundary, or ways of organizing the data so that it scales properly. His example: a metric condition makes an entirely different boundary in the count, while what is not metric is the same set, with a small deviation that is scoped by the metric condition. That architectural certainty may be exploited for smart compression.
14. **Promotion is an understood variance.** The designer states that promotion raises the number of boundaries with an entirely different emergent potential, an understood variance of what is specified, which can be mapped out on demand. Documenting all of this matters, to discover the true scope when scaling the survey operation for deployment.
15. **An honest overestimate is fine.** The designer states that counting boundaries that chess cannot reach, and saying so, is fine: its price is extra bits in storage. Validating that certain navigations can be excluded has a cost that is understood, and would be taken up as it scales the storage cost model, to make the approach more architecturally viable.
16. **Priors are defined by their events.** The designer states that it is now clear, for instance, how priors can be defined architecturally from the navigation events that compose their definition and identification.
17. **Where the complexity is.** The designer states that the count of 522 events says something about the complexity of chess. Variance in metric conditions does not exactly imply more storage, many being deviations scoped by which moves are legal, while the pawn variance added in stage 2 absolutely does. Most of the complexity resides in pawn logic combined with the piece captures of stage 1.
18. **What is being scoped.** The designer states that naming the boundary is the intended goal, and that each prior is still resolved by the survey operation. He is scoping the scale of an exhaustive solution from the variance of boundaries between the start and all possible end points.
19. **Numbering.** The designer states that expressing a numbering of that size is a matter of known, straightforward engineering. It is a properly specified open front, for whatever integrated specification does it most optimally within the program's architecture.
20. **Promotion is rooted in pawns.** The designer states that promotion, though not small, is a pawn-dependent action, in a way a metric condition that results from the pawn, so its complexity is rooted in pawns.
21. **The dependencies for progression.** The designer states that this is not the only thing being scoped. There is also the dependency tree for progression: understanding what needs to be resolved, based on which irreversible segmented boundaries are still reachable. For instance, to progress and resolve priors, all the exits can be scoped with their generators, and how the nodes connect can be understood better with the stage 3 events and the naming of boundaries, to map the dependencies required to resolve the survey operation.

---

## 2. The approach in short

    identity of a boundary  =  identity of an anchor point  +  navigation events

- **The anchor is stated outright** [statements 3 and 8]. The session's reading of the example `krvkr wpa2 bpa6 crwqs`: each side has its king and one rook, there is a white pawn on a2 and a black pawn on a6, white holds the castling right on the queen side, and what is not written is absent.
- **The events run one way**, from the anchor to boundaries downstream of it [statement 7]. With no events, the identity is the anchor itself. The anchor is chosen, so another one can be used wherever that is cheaper, or where the boundary is not downstream [statement 8].
- **The engine works the identity out** from what it knows of a board state, and fetches by it [statement 5].
- **A boundary** is (x,y,M): each side's pieces and the metric conditions that define it [chaining 17, 19]. A navigation event is an irreversible change to x, y or M [chaining 11, 18]. Turn order is not tracked [landscape §2 item 14].

---

## 3. The navigation events, by stage

The stages are those of the landscape file (§3), and each adds to the one before. "Needs" is what has to be true of the boundary for the event to happen. The codes of stages 1 and 2 are the landscape file's (§2 item 11), apart from the en passant code. The codes `epwa`, `=` and `xcr` are placeholders of the session's, for the designer to change; `xcr` is his `cr` with the `x` of a capture.

### Stage 1: pieces other than pawns are captured

| Event | Written | Needs | Changes | How many |
|---|---|---|---|---|
| A piece is captured | `xwq` `xbr` `xwl` `xwd` `xbn` | a piece of that colour and kind is there | one fewer of it | 10 |

The kinds are queen, light-squared bishop (`l`), dark-squared bishop (`d`), knight and rook, for each colour. Which piece makes the capture does not matter, unless it is a pawn [landscape §2 item 10].

### Stage 2: pawns, without promotion

| Event | Written | Needs | Changes | How many |
|---|---|---|---|---|
| A pawn is captured on its square | `xbpc3` | that pawn on that square | the pawn is gone | 96 |
| A pawn arrives by a step | `wa3` `ba6` | its pawn on the square behind, and no pawn on the square | the pawn is one rank on | 80 |
| A pawn moves by capturing | `wb2xc3` | its pawn on the first square, and an enemy man to take | the pawn is one rank on and one file over | 140 |
| En passant becomes available | `epwa` | a two-square step that leaves an enemy pawn beside the square reached [landscape §2 item 8] | the condition holds for one ply | 16 |

A pawn that moves by capturing always carries one capture event with it. The en passant condition ends with whatever move is made next [chaining 18], so its ending has no code of its own. The landscape file likewise holds no connection for letting the capture lapse (§5 item 7).

### Stage 3: promotion and castling rights

| Event | Written | Needs | Changes | How many |
|---|---|---|---|---|
| Promotion by a step | `wa8=q` | its pawn on the square behind | the pawn is gone, one piece is added | 64 |
| Promotion by capturing | `wb7xa8=q` | its pawn on the first square, and an enemy piece to take | the same, with a capture event | 112 |
| A castling right is lost | `xcrwks` `xcrwqs` `xcrbks` `xcrbqs` | the right is held | the right is gone | 4 |

The promoted piece is a queen, rook, knight or bishop. The square decides whether the bishop is `l` or `d`. These rows list what the rules of the game allow. How the generator treats promotion and each metric condition is specified when a boundary requires it [chaining 12, 16, 42]. That the events themselves are exhaustive is statement 11, backed at the end of this section.

**Count.** Stage 1 has 10 events. Stage 2 adds 332 and stage 3 adds 180, which is 522 in all.

**What is not an event.** A terminal condition ends the game inside the boundary and leads to no other [chaining 11]. A move that changes nothing in (x,y,M) stays in the boundary.

### One move can carry several events

[landscape §2 item 10; chaining 12, 17]

| The move | Events |
|---|---|
| A two-square step | `wa3 wa4`, with `epwa` where it applies |
| A pawn captures a queen | `wb2xc3 xbq` |
| An en passant capture | `wb5xa6 xbpa5` |
| The first move of a king that holds both rights, castling included | `xcrwks xcrwqs` |
| A rook captures a rook, corner to corner, both rights held | `xbr xcrwks xcrbks` |
| A pawn captures a rook on its corner and promotes | `wb7xa8=q xbr xcrbqs` |

### What the identity records

An identity records what is there, not what brought it about.

- **Castling.** An event says which right is gone, not which move removed it. A king that moves or castles while holding both rights carries `xcrwks xcrwqs`. A rook that leaves its corner carries `xcrwks` or `xcrwqs`. A rook captured on its corner carries that one with the capture. A king or rook that moves after the right is gone carries none. Losing both rights by a king move, or by each rook moving in turn, reaches the same boundary.
- **Promotion.** A promoted piece and an original of the same kind are counted alike. A boundary with more of a piece than the game starts with can be stated outright as an anchor, without the events that led to it.

### The events are exhaustive over irreversibility

[statement 11] The backing is the clause by clause walk of the Laws of Chess (effective 1 January 2023) in catalog §11.5. The right-hand column, what each rule does to a boundary, is the session's.

| Clauses | Rule | What it does to a boundary |
|---|---|---|
| 2.1 to 2.4 | Board, pieces, initial position | where navigation starts |
| 3.1 to 3.8 | A capture removes a piece or pawn | capture events |
| 3.7 | A pawn only moves forward | pawn events |
| 3.7.3.1, 3.7.3.2 | En passant, for one move | gained by an event, ends with the next move |
| 3.7.3.3 to 3.7.3.5 | Promotion | promotion events |
| 3.8.2.1 | A right to castle is lost for good | castling events |
| 3.2 | A bishop stays on its colour | no event; part of the identity (`l`, `d`) |
| 3.2 to 3.6, 3.8.1 | Moves of the other pieces | nothing made permanent; inside the boundary |
| 3.8.2.2, 3.9, 3.10 | Check, pins, castling blocked for now, legal moves | inside the boundary |
| 1.1 to 1.3 | Players alternate | turn order is not tracked [landscape §2 item 14] |
| 1.4, 1.5, 5.1.1, 5.2.1, 5.2.2 | Mate, stalemate, dead position | the game ends inside the boundary |
| 9.2, 9.6.1 | Repetition | no position from before an event can return, so it stays inside a boundary |
| 9.3, 9.6.2 | 50 and 75 moves | no event; a limit on the chain, restarted only by a capture or a pawn move |
| 4, 5.1.2, 5.2.3, 6 to 8, 9.1, 9.4, 9.5, 10 on | The act of moving, resignation, agreement, claims, clock, conduct | outside the position |

- A move that only gives up a castling right, or lets en passant end, changes the boundary and carries the move count across [`boundary_board_states.md` §7 says this of castling]. The limit itself is variable.
- En passant as read here [landscape §2 item 8] also makes a boundary where the pawn beside cannot legally capture, which catalog §11.1 did not count. That is an extra boundary and leaves nothing out. It is the one case in which a repetition, as the Laws define it, spans two boundaries.
- As catalog §11 says of its own walk, this records that no residual is found against the clauses listed. `check_boundary_events.py` plays random games and tests that the change made by every legal move it meets is expressed by the events.

---

## 4. What the events need from each other

1. **A pawn goes one way, a rank at a time.** To reach the 6th rank it has passed the 3rd, 4th and 5th [statement 10]. A two-square step passes the 3rd without stopping there, and is written `wa3 wa4` [landscape §2 items 7 and 10].
2. **The ranks are fixed, the file is not.** A capture moves a pawn one file over. A pawn on a6 need not have stood on a3, a4 or a5.
3. **Every change of file costs the other side a man.** Between an anchor and a boundary downstream of it, one side's pawns cannot have moved over more files than the other side has lost men.
4. **Pawns do not pass through each other.** A step needs a square with no pawn on it. From the example anchor, the white pawn on a2 cannot step past a5 on its own file while the black pawn stays on a6. It can get further only by capturing onto the b-file.
5. **A pawn that is captured or promoted does not come back.**
6. **Pieces only become fewer, except by promotion.**
7. **A bishop stays on its colour** [landscape §2 item 6]. A pawn that captures a bishop captures the bishop of that square's colour.
8. **A castling right is only ever lost** [chaining 21]. It needs the king and that rook on their home squares. A king move loses both of that side's rights. A rook that moves, or is captured, on its corner loses one [chaining 18; catalog §11]. From the example anchor, capturing the white rook on a1 is `xwr xcrwqs`.
9. **En passant comes only from a two-square step**, and is gone after the next move [chaining 18].

These are needs on the boundary. Whether the pieces can be arranged on a board so that a move happens is the check of what is possible, which the landscape file leaves for later (§4).

---

## 5. Open by design

These are fronts of integrated specification, and none of them is a gap [statement 9]: how an identity is represented and encoded; which anchor points there are, how they are stated and how many; when events are written beyond an anchor and when another anchor is used; what holds the repository the engine fetches from; and whether boundaries that chess cannot reach are validated and excluded, which trades that work against bits in storage [statement 15].

**The open item now** [statement 13]: leveraging the exhaustive list of events to organize the information, so that boundaries are told apart in few bits and the data scales. The designer's example is a metric boundary and the same pieces and pawns without the condition.

---

## 6. The session's notes (not statements of the designer's)

1. **Different events can reach one boundary.** From an anchor with white pawns on a2 and b2, the boundary with one white pawn on a3 and one black knight fewer is reached by `wa3 xwpb2 xbn` and by `xwpa2 wb2xa3 xbn`. The engine has the position and not the route to it. So whatever is written after the anchor would be worked out from the position and the anchor, by a fixed rule, so that every route to a boundary gives the same identity.
2. **What follows from section 4 may not need writing.** A pawn from a2 to a6 on its own file could be written as the one change, since the steps between follow from it. Writing the events one by one and writing only what differs from the anchor are both possible representations on the open front, and there may be others.
3. **Repetition history and the 50-move count** are carried in play. The session's reading is that they do not define a boundary [`boundary_board_states.md` §7; catalog §11.1].
4. **A ceiling on the number of stage 3 boundaries** [statement 12].

    | Counted | Boundaries | Bits to number them all |
    |---|---|---|
    | Pieces and pawns, promotion included | 7.7 x 10^20 | 70 |
    | With castling rights | 5.9 x 10^21 | 73 |
    | With en passant too | 7.7 x 10^21 | 73 |

    Turn order is not tracked. The only needs applied are: one pawn to a square on ranks 2 to 7, a missing pawn for each piece beyond the starting set, a rook for each castling right, and free squares behind a pawn that has just stepped. Boundaries that chess cannot reach are still counted, so the true number is lower. About nine in ten of those counted carry a castling right or en passant. The landscape file's 1.1 x 10^21 for stage 2 (§5 item 8) let two pawns share a square; with one pawn to a square it is 2.5 x 10^20.

    Promotion's share [statement 14]: where no side holds more of any piece than the game starts with, the count with castling rights and en passant is 2.4 x 10^21, against 7.7 x 10^21 in all. So about two in three of those counted exist only through promotion. Each piece beyond the starting set takes one missing pawn, which bounds in advance what a side can hold.

    The price of the overestimate [statement 15], if every boundary is given a number of one fixed width: each halving that exclusion achieved would save one bit, so a true count a tenth of the ceiling would save about 3 of the 73.
5. **A metric boundary against the same pieces and pawns without the condition** [statement 13]. These are the session's reasoning from the rules, offered for correction.
    - **En passant**: each of its board states is a board state of the plain boundary with one more move. Its value for the side to move is the better of the value without it and the value of the capture, except where the capture is the only legal move and the side is not in check. The Syzygy probing code of the python-chess library works it out this way when a position is looked up.
    - **A castling right** holds the king and that rook on their home squares [chaining 19], so the boundary has few board states. King and rook against king has 399,112 legal board states without a right and 105 with white's queen side right, before any folding by symmetry. A move of that king or rook leaves for the boundary without the right.
    - **One direction carries over.** Apart from the en passant exception above, the extra option never hurts the side that has it. (Castling is never the only legal move, since the king can then also step toward the rook.) So a forced win for that side without the condition is also one with it, and, outside the exception, a forced win for the other side with the condition is also one without it. Neither carries the opposite way. This has not been run.
    - **What this could allow,** if the designer wants it: a metric boundary that refers to the priors of the plain one where they carry over, and stores only where it differs.
6. **Each layer's share of the ceiling** [statements 17 and 20]. The layers multiply, so their bits add.

    | Layer, added in this order | Events | Bits |
    |---|---|---|
    | Pawn moves and pawn captures | 316 | 55.5 |
    | Piece captures | 10 | 12.3 |
    | Promotion | 176 | 1.6 |
    | Castling rights | 4 | 2.9 |
    | En passant | 16 | 0.4 |
    | All | 522 | 72.7, so 73 |

    The number of events does not measure the share: the 4 castling events multiply the count more than the 176 promotion events do, with castling added before promotion or after it.
7. **Boundaries and board states are different measures** [statements 17, 18 and 20]. Promotion adds under 2 of the 73 bits to the number of boundaries, but it adds pieces, which move inside a boundary, and almost all board states involve it. Published figures, not the session's counts: approximately 4.8 x 10^44 legal positions (tromp.github.io/chess/chess.html), against fewer than 4 x 10^37 legal diagrams without promotion (arxiv.org/html/2112.09386v2). A diagram leaves out turn order, castling rights and en passant, so the two are not counted alike, but the gap is in the millions. So the scale of an exhaustive solution rests on the number of boundaries, which has a ceiling here, and on what the survey operation keeps in each, which has not been measured.
8. **Numbering** [statement 19]. Giving each counted boundary its own number and getting the boundary back from the number is known as ranking and unranking, or enumerative coding. The needs of note 4 tie the choices to each other, and the ceiling already counts through them. It is not written or tested here, and its speed bears on the cost model. The number names a boundary; a prior inside still needs its board state key. Leaving unreachable boundaries out of the numbering is the harder part, and is the trade of statement 15.
9. **The dependencies for progression** [statement 21]. The session's reading. No code computes this map yet.
    - An exit that leaves a boundary is the events of one move together (section 3). The ending of en passant has no code, so every move from a boundary with en passant leaves it. Terminal exits lead to no other [chaining 11].
    - Applying those events to the name of a boundary gives the name of the destination [chaining 35]. Doing the same from each destination lists everything downstream that the pieces and conditions allow. What is downstream is resolved before a boundary that depends on it [chaining 32].
    - No chain of exits returns to a boundary, so there is always an order that takes downstream first. Different routes meet (note 1), so each boundary stands once in the map, however many lead to it.
    - Whether the board allows a move to happen is the check of what is possible, left for later [landscape §4]. So the map may list a dependency that never arises. On statement 11, it leaves none out.
    - Example: `krvkr` leaves by capture to `krvk` or `kvkr` [chaining 33], and each of those to `kvk`. A mirror can let one resolution serve two [chaining 9].
    - What the generator carries across each exit stays open [chaining 26, 36].

---

## 7. Provenance

Written on 6 December 2026 by the session, at the designer's direction, from his statements in that conversation. Sections 3 and 4 are the session's listing from the rules of the game, together with the statements and files cited. No other file was changed, and no other file points to this one yet. Revised the same day for statements 11 to 13: the backing for statement 11 in section 3, the open item in section 5, and notes 4 and 5 in section 6. Revised again for statements 14 to 16: what the identity records (section 3), the exclusion front (section 5) and promotion's share (note 4). Revised again for statements 17 to 21: notes 6 to 9 in section 6, and the layer shares in the check script. It is offered for his correction.
