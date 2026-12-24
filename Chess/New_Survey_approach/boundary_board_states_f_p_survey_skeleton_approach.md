# F Goal: The Skeleton Approach and the Sum of Information a Certification Covers

**Status.** Written on 23 December 2026, at the designer's direction, from his statements of 23 December at 13:07, 13:11, 13:22 and 13:37 (Chicago time). It is an open front for integrated specification consideration in optimization mode. It is the session's compilation, offered for his correction. Section 1 is his statements as compiled. Sections 2 and 3 are the session's articulation of them. Section 4 applies it to examples. It adds no primitive, changes no other file and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11). Nothing for this front is built in the program.

**How to read it.** `[CRderivation n]` is the global choice region derivation file, `[obstruction n]` the exit obstruction file, `[region n]` the choice region description file, `[terminal n]` the terminal exits file, `[navexits n]` the navigation exits file, `[off-host n]` the off-host file, `[overview §n]` the program overview, and `[method n]` the method file. "The session" is the AI session that compiled this file. "The designer" is the owner of the program.

---

## 1. The designer's statements (23 December 2026)

*The session's compilation, kept close to his words. He may replace them with his own text.*

1. **Where the program stands, and what is not yet resolved.** (13:07) The program is well defined and understood at a high level, not entirely built, but specified to closure for what is being done. The certification of the global choice region and the progression of the optimization mode front may not be fully resolved in scope understanding: the requirements to make progress while mitigating storage, as an iterative, progressive process.
2. **The equilibrium understanding.** (13:07) Optimal choices by both sides obstruct navigation to a positional advantage gained at the cost of a material imbalance. So if an imbalance emerges under optimal play, it is because it can be compensated.
3. **The structure of the problem space can be used.** (13:07) Take an ISB where the pieces are equalized, then consider the imbalances and which optimal routes would be viable. Theoretical intuition: with an understanding of how the equilibrium upstream breaks down into the downstream dependent ISBs, built forward to back to resolve the space between, something can be understood that he had not considered. This has to reckon with the downstream dependents that are needed to build up to it.
4. **The skeleton.** (13:07) The exit generator for an ISB informs which ISBs it can navigate to. Without any work to resolve optimality, one can map how those exits enter an ISB, how those entrances connect with the exits generated in that downstream ISB, and so configure the downstream dependency skeletons throughout the ISBs in reach. This is to be understood agnostically of any explicit ISB, since it is the exit generator that informs it.
5. **What the skeleton covers.** (13:07) Terminal exits (checkmate) are an end condition within the ISB and are not the concern here. Every navigation exit event is a change from the ISB to a reachable ISB, over the combinatorics of the ISB whose exits are generated. This gives an explicit structure for exit obstruction closure: excluding exits as obstructed by choice regions, and eventually excluding entire ISBs as reduced to draws.
6. **Progression.** (13:07) The best approach is one where this exclusion can be progressed upon iteratively, within constraints that allow future progression under the cost model. The focus is to define the underlying, already determined requirements that are being managed within cost model considerations.
7. **The sum of information.** (13:07, 13:22) Progress on the optimization mode front can be thought of in terms of the information required to certify the space, and how the mode compresses it: the reduction of storage from exit obstruction and from the progression of the front, the move to generative understanding in place of storing the landscape in a form, classification of board states from the moves to reach an exit, and the sum of the opportunities that fit within the allowance of the cost model. This sum is the hinge of the cost model measurement at each iterative step (section 3).
8. **An unreachable ISB and an insufficient material ISB.** (13:07) KvK is treated as drawn because of insufficient material. The treatment of KvK and of an ISB certified unreachable under optimal understanding is indistinguishable. The reasons differ: the unreachable ISB has optimal understanding that is simply not cared about.
9. **What certifying the global choice region does downstream.** (13:07) Once it is certified, assuming it exists, the downstream dependent ISBs it does not extend into are obstructed by definition.
10. **Savings may be unequally distributed.** (13:07) The last iterative steps may give the greatest savings. An ISB with n exits may have n-m obstructed, while the remaining m are not certified until significantly more iterations are done. It is not clear whether the difficulty of obstructing a given exit can be calculated. An open exit may enter an ISB whose own exits then stay unobstructed, branching into further complexity that must be accounted for in storage, and that complexity is the information required to provide the closure upstream.
11. **What is carried.** (13:07) Complexity that accumulates through progression is carried forward. The work done to certify exit obstructions is also in the storage burden unless the entire ISB is obstructed. Otherwise information must say which exits are not obstructed and the landscape of the ISB that can be navigated with respect to them, allowing for don't care draws. Whether obstruction savings accumulate into storage savings at scale is a legitimate open question, especially where building back to front from retrograde is needed.
12. **Draw terminal exits, selectively.** (13:07) Terminal exits are checkmate. In one operative instance, for the purpose of certifying a given exit, draw terminal conditions can be included in the generator, to certify that the path cannot be taken even when forced draws are considered. The principle is then applied systematically to the navigation exits of an ISB, to reduce the certification and storage burden.
13. **Material balance and positional advantage.** (13:07) From a chosen ISB one can choose the material balance to consider, skeleton down from it to the frontier of the mode's progress, and separate material imbalance from positional advantage. Positional advantage is informed by downstream resolution. It can inform where upstream obstructions emerge, since the advantage may be a commitment made upstream: the ways to enter may be obstructed by the optimal understanding of the advantage downstream. The skeleton can show which entrances to a chosen ISB would be required to force a commitment to positionally advantaged positions, relative to material balance or imbalance. If there is always an upstream choice that avoids it, the advantage never emerges.
14. **Possible and reachable.** (13:07) A board state may be possible to arrive at without being reachable under optimal understanding upstream. Classifying the entrances by positional advantage against material balance scopes the exit obstructions required to resolve certification.
15. **The scope of the entrances.** (13:11, 13:22) Full entrance understanding needs the skeleton extended to enumerate every possible entrance into a chosen ISB. Considering the sum of the entrances, and scoping from a chosen ISB while leaving the entrances question for later, are distinct methodological operative choices with their own costs and benefits. Which scope to use is an open front integrated specification. Choosing one over the other with no cost model understanding violates the method.
16. **The informational value does not depend on the approach.** (13:22) For any scope of certification there is an already predetermined amount of information to be considered, which the program compresses and manipulates. Regardless of approach that informational value is the same. It may not be calculable before an attempt. It can be calculated once attempted, and with certainty once resolved within the scope.
17. **The relative scalar.** (13:22) The information can be considered uncompressed, in whatever data schema it would be uncompressed to, which gives a relative scalar for the savings the program provides over iterations of progression on the optimization front. This has direct consequences for the method's cost model measurements and for information theory.
18. **Why it may not be calculable, and what the figure is for.** (13:37) The information requirement can be understood from combinatorial calculation over ISBs and their dependents. If the calculation can be generated for any given ISB, the burden of the landscape and its dependencies can be understood from their sum on the relative scale, against the sum of the current compressed version. "May not be calculable" does not mean there is no way to calculate it. Storing a figure for each of 10^21 ISBs costs 10^21 times the average storage for one figure, so calculations made before operation and kept to build on are not viable, and a generative, agnostic approach is required. The calculation may be of benefit, but its cost, weighed against simply progressing optimization mode and reducing complexity, may mean it has no real impact on arriving at a result that fits the allowance. What fits the allowance may be emergent. The total information size may help at the end to show how much the approach saved. It is cost model understanding that shows how well the program works. The program's progression does not exactly depend on it.

---

## 2. The general operation (the session's articulation, for correction)

### 2.1 The skeleton

For any ISB X, the exit generator takes X's definition alone and gives its moves as internal, navigation exit or terminal exit [overview §7].

- **Down.** Apply every navigation event that X admits [navexits 21, 24]. Each gives a target ISB. Repeat from each target. The result is a directed graph rooted at X: nodes are ISBs, edges are exits by event. It has no cycles, since navigation is one way.
- **Up.** For any node Y, run the events in reverse and enumerate every ISB with an event that arrives at Y. These are all of Y's direct entrances. The downward graph from one root does not contain them all.
- **Full ancestry.** Repeating the upward step reaches toward the initial position.

The skeleton comes from definitions. It needs no board state to be classified. Whether it is kept or generated again is a cost model choice; at one byte an ISB over the whole landscape it would itself be of the order of 10^21 bytes [obstruction 22].

### 2.2 What the skeleton gives and what it does not

| From definitions | Needs classification of board states |
|---|---|
| Which ISBs an ISB can reach, and by which events | Whether an exit is open or closed |
| Every direct entrance to an ISB | Whether an entrance is reachable under optimal play |
| What hangs downstream of an edge | How hard an edge is to close |

### 2.3 Closing an exit

An exit is an edge from source X to target Y, carried by moves from board states of X into board states of Y.

- **Choice stays choice.** Only an exit from a draw state into a draw state keeps play in the choice region [obstruction §3, item 20]. So from the target's side, what bears on the edge is Y's draw set; from the source's side, which draw states of the scope have such a move.
- **Closed as a source, closed as a target.** The two classes and their direction are in [CRderivation 14, 15]. The skeleton is what supplies "every entrance".
- **Candidate entrances from the target side (the session's idea, not evaluated).** Where Y's draw set is known, moving each of its states back across an event lists the board states of each source that could enter it, without flooding the source. Which of them are draws and reachable still has to be resolved.
- **Selective draw terminals (statement 12).** Where Y has not been flooded and is treated as forced with checkmate only, adding the draw terminal conditions for that instance recovers the draws that bear on the edge [CRderivation 11, 12]; [terminal 10, 13, 14]. The general generator is unchanged. Where Y has been flooded exhaustively, unresolved is already a draw.

### 2.4 Material balance and positional advantage

A navigation event changes the material, the pawn placement or a metric condition. The skeleton therefore shows, from definitions, which edges lead toward an imbalance. What a downstream resolution adds is whether the imbalance is compensated (draw) or not. A positional advantage found downstream marks a set of board states. Their entrances are where a commitment to it would be made. The question upstream is whether the side that would be worse off can always keep play away from those entrances. If it can, the branch does not emerge. The session reads this as a retrograde seeded with entrances in place of mates, whose cost inside the source is open.

### 2.5 The scope of the entrances: an open front

Two operative choices, neither taken (statement 15):

| | Sum of all entrances into Y | Scoped from a chosen root, other entrances left for later |
|---|---|---|
| What the closure holds for | Y wherever it is entered from | The scope from the root only |
| What it has to carry | The certificates for every entrance | Its condition, and which entrances are not yet considered |
| What it might buy (not measured) | A certificate that need not be revisited for a new entrance | A closure reached with less to resolve |

Further choices may be composed, and the two need not exclude each other. [CRderivation 17, 18] leave a closely related question to the cost model: holding the conditions of a closure against holding the values.

### 2.6 Progression

One iteration, described and not prescribed:

1. Take a scope: a root ISB, a material balance of interest, or a set of entrances.
2. Generate the skeleton down to the frontier already resolved, and up as far as the scope calls for.
3. Classify what the chosen edges need, by whichever description scores lower [region 1 to 6].
4. Record each edge as open or closed, with what the closure rests on.
5. Carry forward what later iterations build on. The figure of section 3 is not a step that progression depends on (statement 18).

**Cascades.** An ISB is released only when every exit that arrives at it is closed [obstruction 7, 23, 24]. While one entrance is open, the ISB stays, with the record of which exits are open, and its own exits keep their targets live. When the last closes, its outgoing edges go with it, which can release ISBs further down. So savings need not arrive in proportion to iterations (statement 10). The skeleton can show what hangs on an open edge. It does not show what closing that edge costs.

**Generative descriptions.** A rule or a sentence with a depth can stand in for stored values [region 1 to 6]; [obstruction 25, 26]. A closure relative to a neighbouring ISB with divergence conditions is another [CRderivation 17, 18]. A downstream dependency may need only enough to value the states the exits land in, and not the whole downstream table [region §3, item 4(b)].

---

## 3. The sum of information as the cost model measurement

Statements 7 and 16 to 18 are the designer's. The notation is the session's, for correction.

**The invariant.** Fix a scope S of certification. The rules already determine what is true over S: for each board state, choice or force. No approach changes it. An approach changes how it is held, what it costs to produce, and how long it takes to answer from.

**The reference.** Declare a schema Σ for holding that understanding uncompressed. U(S, Σ) is its size. It is a relative scalar: it means something only for the S and Σ declared.

**Where it is held decides what it counts against.** The storage limit that drives the cost model is that of a single host. The off-host composition exists to delegate the burden across hosts in roles [off-host 1 to 3], and each host adds capacity modularly without raising the single-host ceiling [obstruction 21]. So what is held is not one total:

- **The burden compared and scored against the ceiling.** The priors, or the descriptions that replace them, with what has to be kept to read them, including which exits are not obstructed (statement 11). Write it H(i).
- **The sum of off-host storage.** The exit generator information and the ledger are held off-host. They are not a burden on the ceiling of the comparison with Syzygy [obstruction 19, 20]; [overview §9]. They count in the off-host sum, which has its own practical ceiling, set by the machines composed [obstruction 19] and by reality [obstruction 22], and reaching them costs speed [off-host 3, 4].

**The measure.** R(i) = U(S, Σ) / H(i), the savings relative to the uncompressed reference. From one iteration to the next one sees how much more of the information is covered and how much the burden grew or shrank. Progression in which H(i) grows faster than what it covers is the accumulation problem of statement 11, seen as a number. The off-host sum is followed beside it and is not added into H(i).

**What it is for, and when it is calculated** (statement 18). R shows how well the program works. Progression does not exactly depend on it. A figure kept per ISB is itself a storage burden over 10^21 ISBs, so where it is wanted it is generated from definitions, or found by progression itself, or totalled at the end. A separate calculation is a composition like any other, taken only where what it tells is worth what it costs.

**Two things to keep apart when generating it** (the session's reading, for correction). The uncompressed size of an ISB under Σ can be generated from its definition. What a certification turns out to need, and what the compressed version comes to, depend on which exits close and on what is built. In a sum over dependents, a dependent shared by several ISBs is counted once.

**What goes with it.**

- Two compositions are compared over the same S and the same Σ [method, "What this asks of a session"].
- R is about storage. Time and coverage are weighed with it [method 8]; how time is weighed is open [overview §9].

**Where earlier statements touch this:** the information of the problem space is fixed [off-host 4]; the savings of a compressed representation are relative to the storage required to certify the understanding [obstruction 26]; there is a total scope of information to certify [obstruction 30].

---

## 4. Examples (to show the principle; it is meant for any ISB)

### 4.1 A small scope: KRvKR

Its navigation events are captures. Downstream: KRvK (KvKR is its colour mirror) and KvK. The choice region is given by a depth of 7 plies, counted to a mate or to a winning capture, where the count restarts, and the downstream values it needs from KRvK are given by a one-ply rule [region §3, items 4, 12]. So what S needs from its dependents is smaller than their tables.

### 4.2 A skeleton: KQRvKQR (pawnless edges, colour mirrors merged)

    KQRvKQR
      -> KQRvKQ, KQRvKR
    KQRvKQ -> KQRvK, KQvKQ, KQvKR
    KQRvKR -> KQRvK, KQvKR, KRvKR
    KQRvK  -> KQvK, KRvK
    KQvKQ  -> KQvK
    KQvKR  -> KQvK, KRvK
    KRvKR  -> KRvK
    KQvK, KRvK -> KvK

It meets the four-man frontier only through the five-man ISBs. The upward step adds what this downward graph leaves out: KQRvKR is also entered by captures from ISBs with more material, such as KQRRvKR and KQRvKRN, and by promotion from ISBs with pawns.

### 4.3 An edge: KQRvKR into KQRvK

The event is White capturing the rook, so Black cannot decline it by choosing. The edge is closed for a scope if no draw state of KQRvKR in that scope has a capture into a draw state of KQRvK.

Measured on 21 December 2026 with the survey tool of the scripts, with a forced draw check added (folded states, pawnless):

| ISB | States | Draw states |
|---|---|---|
| KQRvK | 2,571,940 | 17,684 |
| KQvKR | 2,467,122 | 87,481 |
| KRvKR | 2,695,812 | 1,892,778 |

A control that counted stalemate as a loss left no draws in KQRvK, so each of its draws rests on a stalemate. These figures are of targets. They say nothing about how hard an edge is to close.

### 4.4 The same operation on imbalance from a fuller ISB

From an equal-material ISB such as KQRNBvKQRNB (letters for piece kinds, as the designer wrote it), one can take the imbalanced targets one or several events down, skeleton between them and the root, and ask of each which entrances keep a draw.

---

## 5. What is open

1. **The scope of the entrances** (2.5): which operative choice, or what composition of them, scores lower, and where.
2. **Accumulation.** Whether obstruction savings accumulate into storage savings at scale, with the back to front work counted.
3. **Difficulty of an edge.** Whether it can be calculated, or estimated, before the attempt.
4. **The reference schema Σ and its totals.** Which to declare, whether totals over an ISB and its dependents can be generated without enumerating them, and whether the figure is worth that cost.
5. **Forward from the equilibrium** (statement 3). What an understanding of how the upstream equilibrium breaks down gives before the downstream dependents are resolved.
6. **What is carried between iterations,** so that later progression stays possible: retractable certificates [obstruction 25], conditions, or regeneration.
7. **Positional advantage.** How it is recognised and held, and what the retrograde from its entrances costs.
8. **The cost of the skeleton** itself, generated or kept.
9. **The premise** that the initial position is a draw, which is not proven; the conclusions about reachability rest on it [CRderivation §5, item 7].

---

## 6. Links

| Topic here | File and place |
|---|---|
| Order of the derivation; closed as source and target; conditional closure | global choice region derivation, statements 8 to 18 |
| Closure over the sum of the exits; ledger; marker; ultimate scope | exit obstruction, statements 7, 23 to 26, 30, 32 |
| Descriptions of the choice region and their depths | choice region description, statements 1 to 6 and section 3 |
| Draw terminal exits and draw logic at closure | terminal exits, statements 10, 13, 14 |
| The 522 events | navigation exits, statements 21, 24 |
| Off-host storage and cost | off-host, statements 1 to 5, 7; exit obstruction, statements 19 to 22 |
