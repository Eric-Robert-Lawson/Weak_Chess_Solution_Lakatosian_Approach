# How the second composition fits together, against the standard Syzygy picture

Dec 10, 2026 · @Eric

The second composition keeps Syzygy's decoupled WDL and DTZ architecture and changes what is stored, where, and when it is made. This document sets it beside the standard picture so a new session can see the whole idea at once.

## Status and sources

This is the session's synthesis of the designer's direction of 10 December 2026, written so that a new session carries the same picture. It adds no decision. Nothing in it has been run, built or measured.

- **(designer)** marks a statement taken from the designer's document *Second survey composition: Syzygy's architecture with the viable survey parts*, or from the designer's statements in this session.
- **(reading)** marks the session's reading, offered for correction.
- The hard core (main document §14 items 7 to 11) is not touched. The composition is integrated specification under test, and none of it is written as the hard core.
- Syzygy is described from the designer's research and general knowledge of the format. Its format documentation was not checked here, except that castling positions are excluded and the 50-move rule is handled by assuming the count has just reset (python-chess Syzygy documentation).
- The calculation of this composition against the cost model is the designer's and was not among the documents this session was given. It is taken as stated: calculated as viable, not tested empirically.

## The standard picture

Syzygy slices chess by material and resolves every position in each slice, draws included. It keeps two separate objects: WDL, which says who wins, and DTZ, the distance to the next zeroing move. Each is ordered and compressed for its own purpose, using symmetry reduction and canonical indexing. **(designer)** The architecture reaches its storage efficiency by decoupling the two metrics.

**(reading)** The ceiling is the total volume of everything resolved and stored, and DTZ is the larger part of it. Reaching further means storing more. Metric conditions sit at the edge: castling positions are excluded, and the 50-move count is handled by assuming it has just reset, with cursed wins and blessed losses kept as separate WDL values.

## The composition set against it

The two share the decoupled WDL and DTZ architecture. They differ in the unit of work, in what is stored, and in where the limit sits.

|  | Standard Syzygy | Second composition |
| --- | --- | --- |
| Unit | A material slice | An irreversible segmented boundary with its metric conditions |
| How work starts | Every position of the slice | The generator's exits, which never change, flooded back to front |
| Draws | Resolved and stored | Certified by the process: a position that cannot reach an exit by force is a draw. No explicit per-position certification is done |
| WDL | Stored for all positions | Kept off host. The forced wins and losses the flood reaches |
| DTZ | Stored for all positions | Regenerated on demand off host from the generator and WDL, or stored where that costs less |
| Generator | Not part of the design | Generative, not stored, finds the exits of any boundary as a general function |
| Metric conditions | Castling excluded, 50-move count assumed reset | Part of a boundary's identity, in scope |
| Where the limit sits | Total volume resolved and stored | The working set and the ledger on host |
| Positions the priors hold | All positions of the slice, draws included | **(designer)** The forced wins and losses. The number is not reduced from the earlier survey priors. The saving is in what is stored and where, and in the explicit draw certification that is no longer needed |

## How it works

1. **The generator gives the exits.** **(designer)** It is generative, not stored, and can run off host. It finds the exits of any irreversible segmented boundary as a general function, so it is agnostic to the boundary. The exits never change, and they are the anchors between zones. They are terminal exits inside a boundary, capture exits, and metric exits.
2. **The flood runs back to front from the exits.** **(designer)** Certainty is scoped at each iteration. What each iteration yields is the positions that are forced wins or forced losses for White or Black. Priors are not chosen by the saving they bring.
3. **WDL is what the flood reaches.** **(designer)** Wins and losses are the forced positions. What the flood does not reach, once every exit has been scoped with exhaustive coverage, is by definition a draw. Draws are certified by the process itself. The generator defines every exit and the flood is exhaustive, so a position that cannot reach an exit by force is a certified draw, not an approximation. What is saved is the work of certifying draws explicitly, position by position. This is the only sense in which spacing appears.
4. **WDL carries the understanding downstream.** **(designer)** Where the run shows a path to resolve a position optimally, it is a win or a loss. Where it shows none, the position is directed to a region outside the reach of force. An exit into another boundary takes its value from that boundary, so **(reading)** downstream boundaries are resolved first.
5. **DTZ is regenerated, not stored.** **(designer)** DTZ is the distance to the same exits. It is generated on demand from the generator and the WDL prior, because the flood that resolved the prior bounds the space. It can run off host, and the designer chooses per boundary between storing it and regenerating it. **(reading)** WDL tells the regeneration which positions are decisive, so it only computes distances and does not rediscover the decisive set. This is how the saving is read to arise, and it has not been tested.
6. **No child is stored.** **(designer)** WDL and DTZ together inform which child is optimal between board states.

## Scale, and what lives where

**(designer)** A weak solution spans about 10^21 irreversible segmented boundaries, so even one byte per boundary is not storable, off host or on. Resolved DTZ therefore cannot be kept for every boundary. The generator finds the exits of any boundary as a function, and the WDL priors are kept so that DTZ can be regenerated off host, one boundary at a time, with no need to resolve every boundary at once.

| Object | Where | Role |
| --- | --- | --- |
| Generator | Off host, generated and not stored | Defines the exits of each boundary |
| WDL priors | Off host | The forced wins and losses, and the progression between boundaries |
| DTZ | Generated on demand off host, or stored where that costs less | Distance to the exits |
| Ledger | On host | Manages certification and progression between boundaries within the bounded window |

**(designer)** Generating exits and DTZ can be queued on other machines, so that what a host will need is ready off host before it is wanted. Local storage is then committed to progressing through the boundaries: fetch from off host, use on host, remove when no longer needed, because it is always available off host.

**(reading)** WDL for all the boundaries that matter is still a very large off-host object. The designer's scale argument removes DTZ and the generator from storage and keeps WDL. Whether the WDL volume itself fits the off-host limit is something the cost-model calculation has to show.

## Play, the ledger, and the reach

**The ledger.** **(designer)** It is handled on host and manages certification and progression between irreversible segmented boundaries, and downstream resolution inside the bounded window, within the storage limit. **(reading)** It records which boundaries are resolved and in what order, which are fetched now, and for each boundary whether DTZ is stored or regenerated. Because the host holds only what is being progressed through, the reach is set by the working set and the ledger and not by the total volume resolved.

**Fetching in play.** **(reading)** The same logic extends to play: a host fetches the boundary it is in and the next, uses WDL and DTZ to choose the move, and drops them when the play leaves. No child is held, and nothing else need be local. The designer's document leaves one point open: whether priors or DTZ are also generated and dropped during play, or only while building.

**Where the frontier shifts.** Syzygy's limit is the volume it must store. Here the stored volume is WDL, off host, and the host carries a ledger. Boundaries with metric conditions come into scope, which Syzygy does not currently approach. **(designer)** The composition was calculated against the cost model as viable under decoupling. Whether the saving appears is what empirical testing decides.

## Why the child metric failed, and why this fits

**(designer)** The survey composition tried to hold two savings in one prior: the saving on the board state key from ordering the entries, and the saving from grouping child priors by the iterations of the back-to-front run. The child must also point to a specified prior, which is more information and needs more priors, so the balance explodes. The architecture cannot hold that coupled saving.

**(designer)** Syzygy avoids the coupling by decoupling WDL and DTZ into separate objects, each ordered and compressed for its own purpose. DTZ refers to the same zones the survey calls navigation events between boundaries, and the terminal exits are the points the work runs back from. So the survey's viable parts, which are off-host storage, the ledger, the generator, boundaries with metric conditions, and flooding back to front, compose into the decoupled architecture, and the child metric is removed.

**(designer)** A part can be viable and still fail inside a composition. What decides the outcome is how the composition fits the problem space. The child metric failed on fit, and the parts that fit were not touched by that failure.

What does not carry: the child metric, the d-depth certification and limit and the condition field, spacing as a storage saving (it is read from the flood), and keys written as gaps, which were a spacing saving.

## What to keep in view

None of these is an objection to the direction. They are what the first tests and the cost model have to show.

1. **Exit completeness.** **(reading)** "Unreached means draw" holds only if the exits of a boundary are complete and the boundaries downstream hold certified values. This is the precondition of the WDL prior and of the draw certificate: with complete exits and certified downstream values the unreached positions are certified draws, and without them the result would be an approximation. A generator that finds the exits of any boundary as a general function is the largest piece of engineering left.
2. **Metric conditions in WDL.** How the 50-move count enters the WDL prior under decoupling is open. Syzygy keeps five WDL values, with cursed wins and blessed losses, and the main document follows the rule with no limit kept as a calibration (§7).
3. **Cost of regeneration.** Regenerating DTZ moves cost from storage to speed. The cost model has to count it, per boundary, and the ledger is where the store-or-regenerate choice is recorded.
4. **The WDL volume.** The scale argument removes DTZ and the generator from storage. Whether WDL for the boundaries that matter fits the off-host limit is for the calculation to show.
5. **A fair comparison.** It has to be fair in both directions (cost model item 27). Syzygy can also be hosted off host (cost model 21 and 22), so the baseline is counted both ways, and the same problem space is shown before anything is measured.
6. **Play time.** Whether anything is generated and dropped during play, or only while building, is not stated.
7. **Outcomes.** **(designer)** If the saving does not emerge, the result either calls for another integrated specification or shows that the problem space rebuts the composition. Either tells the programme something it did not know.

**Method accounting.** The hard core is unchanged. Dropped or changed: the child metric, the d-depth certification and limit and the condition, spacing as a storage saving, and keys as gaps. Nothing else is dropped or changed by this document. Syzygy is counted as an outside source twice, as the architecture composed into and as the baseline. The calculation for this composition is not among the documents the session was given, and the new folder should hold it or point to it.
