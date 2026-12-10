# Second survey composition: Syzygy's architecture with the viable survey parts

Dec 10, 2026

## Status and sources

This document records the direction the designer set on 10 December 2026 for a second survey composition: the architecture of Syzygy, composed with the survey parts that proved viable. Nothing in it has been run, built or measured. The designer's position is that the composition was calculated against the cost model as viable, and that testing against empirical results is what remains.

- **(designer)** marks a statement of the designer. **(reading)** marks the session's reading, offered for correction.
- The hard core (main document §14 items 7 to 11) is not touched. Everything below is integrated specification, under test, and none of it is written as the hard core.
- The recorded results of the survey operation are not changed. This document states which of its parts carry into the second composition.
- Outside source: Syzygy's architecture, taken from the designer's own research (quoted in §3) and from the session's general knowledge of the format. It was not checked against the format documentation in this session.

## What the survey operation established

The survey operation is one composition of integrated specifications. Its recorded results, up to four men with window 8 and spacing 2, are no false or missed wins against Syzygy, and priors at 2.14 times the size of the Syzygy WDL and distance files as written, 1.46 times after the gap-key build (empirical record §9). The off-host storage was not built or measured.

**(designer)** One integrated specification, the child metric, is the sole problem for the cost model as it stands. The other specifications are viable, and the survey attempt showed which parts work and which do not. A failed part does not rule out the parts that work (method file).

**(designer)** These survey parts are the viable ones, and each helps the cost model when composed with the others:

- off-host storage
- the ledger
- the generator logic
- the understanding of irreversible segmented boundaries, with metric conditions
- flooding back to front from the exits the generator defines

## Why the child metric cannot be composed

**(designer)** The survey composition tried to hold two savings in one prior. The first is the saving on the board state key, which comes from ordering the entries. The second is the saving from grouping the child priors by the iterations of the back-to-front survey from the exits. The cost saving is then the balance between ordering and grouping.

**(designer)** Defining the child by the grouping does not close the problem, because the child metric must also point to the specified prior in the pool. That is more information. Applied properly it needs more priors, and the balance explodes. The architecture cannot hold the coupled saving the child metric was reaching for.

**(designer)** Syzygy accounts for this by decoupling WDL and DTZ into different prior objects. The designer's research gives the reason in one line: the architecture reaches its storage efficiency by decoupling the two metrics and applying symmetry reduction, canonical indexing and custom compression (asymmetric Huffman compression, as quoted; not verified here). Each object is then ordered and compressed for its own purpose.

**(designer)** DTZ refers to the same zones that the survey calls navigation events between irreversible segmented boundaries, which the generator defines. The terminal exits are zones inside a boundary that end the game within it, and they are also the points the work runs back from. WDL and DTZ together inform which child is optimal between board states, so no child is stored.

**(designer)** This bears on the method. A part can be viable and still fail inside a composition, because what decides the outcome is how the composition fits the problem space. The child metric failed on fit, and the parts that fit were not touched by that failure.

## The direction: what is kept, set aside and removed

**(designer)** The second composition takes the decoupled WDL and DTZ architecture of Syzygy as its host and composes the viable survey parts into it, to see what emerges. It removes the child metric. Spacing is no longer a storage saving, and anchoring is now understood in relation to the exits of the boundaries.

| Part | Status in the second composition | Statement |
| --- | --- | --- |
| Child metric | Removed | **(designer)** A mistake of fit, and the sole problem for the cost model. Child optimality comes from WDL and DTZ. |
| Spacing and anchoring | Spacing: not a storage saving, and read from the flood. Anchoring: now understood in relation to the exits | **(designer)** Anchors are the generator exits, the zones between boundaries where the flood starts. Spacing is what emerges as unresolved draw positions, which cannot reach an exit by force. Nothing in the operation uses spacing to save storage. |
| Off-host storage | Kept | **(designer)** Priors and the progression of priors are held off host. |
| Ledger | Kept, on host | **(designer)** It manages certification and progression between irreversible segmented boundaries. |
| Generator | Kept | **(designer)** Generative, not stored, and can be generated off host. It defines the exits. |
| Irreversible segmented boundaries, with metric conditions | Kept | **(designer)** Syzygy does not currently approach metric conditions. |
| Flooding back to front from exits | Kept, and now the way priors are resolved | **(designer)** Certainty is scoped. |
| WDL prior and DTZ prior | Decoupled, as in Syzygy | **(designer)** Two priors serve one irreversible segmented boundary. |
| Gap keys | No role in the operation | (reading) Gap keys were a saving by spacing, and no spacing saving remains. |

## The process: back to front flooding from the exits

1. **(designer)** The generator gives the exits of an irreversible segmented boundary. The exits never change, and they are the anchors between zones.
2. **(designer)** Priors are resolved back to front from those exits, flooding the landscape of the boundary. Certainty is scoped at each iteration.
3. **(designer)** What each iteration saves is the positions that are forced wins or forced losses for White or Black. It does not choose priors by the saving they bring.
4. **(designer)** The same window logic holds as before. Resolution relative to the exits forms an iterative window, and a deviation from an optimal line forms a new optimal line.
5. **(designer)** After every exit has been scoped with exhaustive coverage, what the flood does not reach with certainty is by definition a draw. The White and Black priors in combination show that the unreached space is the draw.
6. **(designer)** The priors hold the same forced win and loss positions as before. The number of positions in the priors is not smaller.

**(reading)** An exit that leads into another boundary takes its value from that boundary's prior, so the downstream boundaries are resolved first, as in the dependency map of the boundary identity file. Without that, an unreached position could not be called a draw.

## Where WDL comes from, and how DTZ is regenerated

**(designer)** The WDL prior comes out of the same flood. Wins and losses are the forced positions it reaches, and draws are what it cannot reach. Draw positions are certified by the process itself. The generator defines every exit and the flood is exhaustive, so a position that cannot reach an exit by force is a certified draw, not an approximation. This is the only sense in which spacing appears in the operation, and what it saves is the work of certifying draws explicitly, position by position.

**(designer)** The WDL prior carries the understanding forward downstream. Where the back-to-front run shows a path to resolve a position optimally, the position is a win or a loss. Where it shows none, the position can be directed to a region outside the reach of force.

**(designer)** DTZ is the distance to the zones, the same exits as above. It can be generated on demand from the generator and the WDL prior, because the space is bounded by the flooding operation that resolved the prior. The generation can run off host. The designer chooses between storing DTZ and regenerating it from WDL according to the storage burden.

**(designer)** This avoids resolving, generating and storing DTZ for every irreversible segmented boundary. The designer calls this the main saving of the approach. The WDL prior makes the regeneration of DTZ from the generators more effective and efficient.

**(reading)** The WDL prior tells the regeneration which positions are decisive, so the regeneration only has to compute distances and does not rediscover the decisive set. This is a reading of how the saving arises and has not been tested.

## What is on host and what is off host

| Object | Where | Role |
| --- | --- | --- |
| Generator | Off host, generated and not stored | Defines the exits of each irreversible segmented boundary |
| WDL priors | Off host | The progression of priors between boundaries |
| DTZ | Generated on demand off host, or stored where that costs less | Distance to the exits |
| Ledger | On host | Manages certification and progression between boundaries, and downstream resolution inside the bounded window, within the storage limit |

**(designer)** The ledger is the part handled on host. The priors and their progression are handled off host.

**(designer)** Off-host storage removes the burden from the host, but it is limited too. Resolved DTZ cannot be stored for every irreversible segmented boundary of a weak solution: with about 10^21 boundaries, even one byte each is not viable. So the generator finds the exits of any given boundary as a general function, and the WDL priors are kept to regenerate DTZ off host, one boundary at a time, with no need to resolve every boundary at once.

**(designer)** Generating exits and DTZ can be queued on other machines, so that what is needed is ready off host when it is wanted. Local storage is then committed to progressing through the boundaries: fetching information from off host, using it on host, and removing it when it is no longer needed, because it is always available off host.

**(designer)** The flooding back to front is sound, and gives its results axiomatically when done correctly.

## Savings expected, and what is not measured

These savings were calculated against the cost model for the composition under decoupling. None has yet been tested against empirical results.

- **(designer)** DTZ is not resolved, generated and stored for every irreversible segmented boundary. It is regenerated from the generators with the help of the WDL prior.
- **(designer)** Draw positions need no explicit certification. The process certifies them: a position that cannot reach an exit by force is a certified draw.
- **(designer)** The generator is not a storage burden, because it is generative and can run off host.
- **(designer)** Priors and their progression sit off host, so the host holds only the ledger.
- **(designer)** Boundaries with metric conditions are in scope, which Syzygy does not currently approach.

The number of positions in the priors is not reduced (§5, item 6). The expected saving is in what is stored and where, not in how many positions are resolved.

**(designer)** The claim is that the composition was calculated against the cost model as viable. The integrated specifications are jointly compatible under decoupling, and the calculation shows a saving that goes round the storage limit Syzygy presents. It is not a claim that the saving has emerged in practice. Empirical testing decides that. If the saving does not emerge, the result either calls for another integrated specification or shows that the problem space rebuts the composition, and either outcome tells the programme something it did not know. The comparison with Syzygy has to be fair in both directions (cost model item 27), and the same problem space is shown before anything is measured.

## Method accounting

- **Hard core.** Unchanged. The composition above is under test, and no part of it is written as the hard core.
- **Dropped or changed, stated.** The child metric is removed. Spacing is no longer a storage specification and is read from the flood. Anchoring is now understood in relation to the exits. Nothing else is dropped or changed by this document.
- **Viability and composition.** The method file says parts carry across only where architecture and cost match, and that a failed part does not rule out working ones. The child metric is the case that shows both: the other parts stay viable.
- **Outside information sources.** Syzygy is counted twice: as the architecture being composed into, and as the baseline for comparison. Any solver used to check results is a further source and is counted when used.
- **Same problem space.** The piece count, boundaries and metric conditions are fixed before any size or speed is compared.

## Open items and dependencies

1. **Gap keys.** **(reading)** Gap keys were a saving by spacing, and the designer states that no spacing saving remains in the operation. They are read as set aside with it. The designer confirmed on 10 December that spacing is emergent from the flood and is not a storage saving.
2. **Statements 89 to 92** (the n-move rule, answers as differences). The direction does not say whether they carry into the second composition. They are not dropped here, and the question stays open.
3. **Completeness of exits.** **(reading)** The rule that unreached means draw holds only if the exits of a boundary are complete, and the boundaries downstream hold certified values. This is a precondition of the WDL prior and of the draw certificate: with complete exits and certified downstream values the unreached positions are certified draws, and without them the result would be an approximation.
4. **Regenerate or store.** The cost of regenerating DTZ from WDL and the generator, against storing it, is not measured. **(reading)** The choice is made per boundary, and the ledger is where it is recorded.
5. **Metric conditions.** Syzygy leaves out positions with castling rights, and covers the 50-move rule with WDL50 and DTZ50 values that assume the count has just been reset (python-chess Syzygy documentation, https://python-chess.readthedocs.io/en/v1.9.3/syzygy.html). Here the metric conditions belong to a boundary's identity. How the 50-move count enters the WDL prior under decoupling is open. Syzygy keeps five WDL values, with cursed wins and blessed losses, and the main document follows the rule with no limit kept as a calibration (§7).
6. **Play time.** The designer states that DTZ generation can be an off-host process. Whether priors are also generated and dropped during play, or only while building, is not stated.
7. **Joint compatibility.** (designer) Joint compatibility under decoupling was calculated against the cost model in the designer's earlier documents. They show off-host storage, the ledger, the generator and the flooding composing to a saving within the storage limit. It has not been tested empirically. What remains is engineering: specifying the missing parts, above all a generator that finds the exits of any boundary as a general function, and the cost of the methods that resolve the priors. (reading) The calculation for this second composition is not among the documents this session has been given, and the document should point to it.
