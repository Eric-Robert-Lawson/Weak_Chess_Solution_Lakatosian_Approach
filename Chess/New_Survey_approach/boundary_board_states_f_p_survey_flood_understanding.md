# F Goal: The Flood Understanding of the Global Choice Region

**Status.** Written on 23 December 2026 from the designer's statements of 23 December at 15:20 (Chicago time). It records his informal, first principles understanding of the weak solution object and of the route to it, and sets formal work beside it as candidates. It is the session's compilation, offered for his correction. It adds no primitive, changes no other file and does not touch the hard core (`boundary_board_states.md` §14 items 7 to 11).

---

## 1. The designer's understanding (compiled, kept close to his words)

1. **Flooding names a principle.** "Flooding" in the survey operation is not loose wording. It points to search optimization understood through fluid dynamics, over a problem space fixed by the rules of chess, where the rules that govern optimality have a calculable solution.
2. **The containers.** Each ISB is a container. Exits and entrances are holes through which fluid passes into dependent containers. Containers nest: the initial position's ISB is the first parent and holds what is reachable downstream, and KvK is the last container that all paths can end in. The nesting is more abstract than physical space allows.
3. **The two fluids.** One fluid obeys physics and reaches everything it can. The other obeys the laws of optimal play.
4. **The experiment that defines the object.** Suppose the laws of the second fluid are unknown and emergent from first principles, and the containers are built. Pour it into the initial position with no hole plugged and observe. It never passes the holes that optimal play obstructs.
5. **The object is the boundary.** The global choice region weak solution is not the enumeration of every optimal flow. It is the definition of the bounds the flow is held in. Every choice among flows inside is equally optimal, and leaving is sub-optimal. Trajectories are not needed.
6. **What optimization mode rests on.** A container the optimal fluid never fills has no reason to exist. With the optimal understanding one knows which containers are required to fit the solution. A container shown totally obstructed needs no storage beyond a reference that it need not exist.
7. **The program's different problem.** The program cannot pour from the top with the laws in hand. It builds containers from the outermost inward (back to front), learns the laws as it goes, and certifies the obstructions they manifest. The fluid is programmed with the optimality accumulated so far, so that it stops entering exits, and in the end containers, already shown closed.
8. **Plugging against removing.** Plugging holes while keeping every container still carries the whole storage burden. Generation with progression inside the storage allowance is different.
9. **Two separate questions.** Whether the definition of the global choice region fits a reasonable storage allowance, and whether the route that certifies it fits the allowance. The route and the definition each have to.
10. **The open front.** The object and the closure of the problem space are understood. Open: how to manage generation, storage, progression and changes to regenerable per-ISB understanding, over about 10^21 ISBs, so that pruning makes up for the vastness. Whether that fits the allowance is not known, nor whether this approach is the best for it.
11. **What partial progress is worth.** If the weak solution is not reached, any extension of certified optimal play past Syzygy's frontier is still an extension, as the cost model outcomes show.

---

## 2. Formal work set beside it (the session's research, 23 December 2026)

These are candidates from other fields. Each holds its certainty in its own scope [method 14]. None has been applied to the composition, and no saving is claimed.

| In the designer's picture | Formal name | Where the match ends |
|---|---|---|
| Water filling a maze | Lee's algorithm, breadth first wave propagation (1961); micromouse flood fill | One chooser, shortest path. No opponent |
| The survey flood from exits back | Retrograde analysis; attractor computation in reachability games | Close match |
| The bounds that hold optimal flow | Winning region of a safety game [overview §6] | The program's region is the intersection of two sides' sets [overview §6] |
| Pouring from the top while learning the laws from the bottom | On-the-fly game solving: forward exploration with backward propagation (Liu and Smolka; Cassez and others 2005) | Developed for software and timed systems; its memory cost at this scale is not examined |
| Definition small, route large | Checkers weakly solved (Schaeffer and others 2007): proof tree searched forward into endgame databases built backward | One game, one value; a proof, not a region held per segment |
| Literal fluid flow for search | Harmonic potential fields in robot path planning | Continuous space, no opponent. Shares the image more than the structure |

Sources: [Lee algorithm](https://en.wikipedia.org/wiki/Lee_algorithm); [Cassez and others, on-the-fly timed games](https://uppaal.org/texts/cdfll05.pdf); [Schaeffer and others, Checkers Is Solved](https://www.cse.sc.edu/~mgv/csce580sp17/gradPres/schaeffer_CheckersIsSolved_Science2007.pdf); [harmonic potentials and fluid flow](https://typeset.io/pdf/real-time-path-planning-using-harmonic-potentials-in-dynamic-44jhvzlnb5.pdf). Read through search results and summaries, not in full.

Checkers figures as reported there: about 5 × 10^20 positions; endgame databases of 3.9 × 10^13 positions in 237 GB; forward search of about 10^14 computations; a stored proof tree of about 10^7 positions.

---

## 3. A distinction the formal work draws (the session's reading, for correction)

The flow has two sides. To certify that one side can always hold the draw, one draw keeping hole for that side at each of its positions is enough, with every hole the opponent may use left open; the same again for the other side. The set filled by every optimal move is larger than the set such a pair fills. Both bound optimal play in a sense, and they differ in how many containers are filled. It is a candidate for the cost model and is not chosen here.

---

## 4. What is open

1. Statement 10, the management of the route within the allowance.
2. Whether on-the-fly solving composes with the back to front survey, the ledger and the off-host composition.
3. The size of the route against the size of the definition (statement 9), for which checkers is one data point in another game.
4. Which set is certified (section 3).
