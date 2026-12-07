#!/usr/bin/env python3
"""
Stage 1 of the boundary landscape: the capture exits of the pieces other than pawns.

The network is a list of nodes. A node is an irreversible segmented boundary. It has an id (the
initial position is 0) and its pairs: (the navigation event of a connection, the id of the child it
reaches). Nothing else is stored in a node. The identity of a node comes from walking the network
from id 0 and applying the events on the connections, one after another: a boundary is the initial
position with the pieces taken by the events along the route. Every route that reaches the same
conditions reaches the same id.

The ids are static. They are handed out once, in a fixed order: a breadth first walk from the root,
each node's connections taken in the order of EXITS. Later stages keep these ids as they are.

Events are short codes: x + colour + kind, e.g. xwq is the capture of the white queen, xbr of a
black rook, xwl of the white light-squared bishop, xwd of the white dark-squared bishop
(landscape file section 2, item 11).
Run: python3 build_landscape_stage1.py [ids FIRST LAST] [out.json]   (the whole network by default, or only the nodes with ids FIRST to LAST)
"""
import json, sys

# (colour, kind, how many of it stand in the initial position). Bishops are two kinds, l (light-squared)
# and d (dark-squared), since a bishop stays on its own colour and capturing one is not the same
# boundary as capturing the other.
KINDS = (("q", 1), ("l", 1), ("d", 1), ("n", 2), ("r", 2))
EXITS = [("x%s%s" % (c, k), most) for c in "wb" for k, most in KINDS]      # event name, how many can be taken


def children(taken):
    """taken: how many of each exit's piece are gone (one number per EXITS entry).
    Returns [(event, taken after it)] in the order of EXITS."""
    return [(name, taken[:i] + (taken[i] + 1,) + taken[i + 1:])
            for i, (name, most) in enumerate(EXITS) if taken[i] < most]


def build():
    """Hand out the ids and return (ids: taken -> id, nodes: [(taken, [(event, child id)])])."""
    root = (0,) * len(EXITS)
    ids, order = {root: 0}, [root]
    for taken in order:                                      # order grows while it is walked
        for _, child in children(taken):
            if child not in ids:
                ids[child] = len(order); order.append(child)
    nodes = [(t, [(e, ids[c]) for e, c in children(t)]) for t in order]
    return ids, nodes


if __name__ == "__main__":
    args = sys.argv[1:]
    first, last = 0, None
    if args[:1] == ["ids"]:
        first, last, args = int(args[1]), int(args[2]), args[3:]
    ids, nodes = build()
    last = len(nodes) - 1 if last is None else min(last, len(nodes) - 1)
    out = args[0] if args else "landscape_stage1.json"
    part = nodes[first:last + 1]
    with open(out, "w") as f:
        f.write('{\n  "about": "Boundary landscape, stage 1: the capture exits of the pieces other than pawns, nodes with ids %d to %d. A node is an id (the initial position is 0) and its pairs: [event, child id]. The identity of a node comes from walking from 0 and applying the events.",\n' % (first, last))
        f.write('  "nodes": [\n' + ",\n".join("    " + json.dumps({"id": first + k, "to": [[e, c] for e, c in p]}) for k, (_, p) in enumerate(part)) + '\n  ]\n}\n')
    print("wrote %s: %d nodes, %d pairs" % (out, len(part), sum(len(p) for _, p in part)))
