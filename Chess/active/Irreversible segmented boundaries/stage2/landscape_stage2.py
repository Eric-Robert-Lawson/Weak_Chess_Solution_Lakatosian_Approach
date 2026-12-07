#!/usr/bin/env python3
"""
Stage 2 of the boundary landscape: pawn moves and captures, with en passant. No promotion.

The network is a list of nodes. A node is an irreversible segmented boundary: an id and its pairs,
(the navigation events of one move, the id of the child). Nothing else is stored in a node. The
identity of a node comes from walking the network from id 0 and applying the events on the
connections one after another (apply_move() does that, and the same function is used to build the
network). Routes that reach the same conditions reach the same node, whatever events they used.

IDS ARE STATIC AND GIVEN IN A FIXED ORDER
  Ids 0 to 5183 are the stage 1 nodes (no pawn has moved), exactly as stage 1 numbers them.
  Every other node takes the next id in the order a breadth first walk from 0 first meets it:
  nodes are expanded in the order they were met, and a node's pairs are taken in the order the
  moves are generated in children().

EVENTS (landscape file section 2, items 10 and 11)
  xwq xbr ...   capture of a white queen / black rook; xwl xwd: the white light- / dark-squared bishop
  wa3 ba6       the white pawn arrives on a3 / the black pawn arrives on a6 by a step
  wb2xc3        a pawn capture: colour, initial square, x, square it lands on
  xbpc3         the black pawn on c3 is captured (capturer irrelevant unless it is a pawn, whose own
                move is its own event). A pawn capture of a piece is the pawn's move plus xbq etc.
  A move can carry several events, kept together in one pair: a two-square step is 'wa3 wa4', a pawn
  capture of a queen is 'wb2xc3 xbq', en passant is 'wb5xa6 xbpa5'.

EN PASSANT (the designer's account, landscape file section 2, item 8)
  An en passant boundary is the same boundary with the one addition that the capture is available: it is
  its own node. It reaches every child the same boundary without en passant reaches, and the en passant
  capture is one additional child. Any move from it leaves it, so those children are the same nodes.
  It is reached by a two-square step that leaves an enemy pawn beside the square the pawn reached, as the
  rule of chess has it (the designer approved this reading, 6 December 2026).

Settled by the designer for every stage:
  * Turn order is not tracked: each boundary handles the board states in its region with either side to move.
  * Whether a navigation can happen in chess is not checked here: it is extra information that can be left unused.

Other choices of mine, marked for review:
  * A piece cannot be taken more times than it stands in the initial position, and a pawn capture of a
    bishop on a square can take only the bishop of that square's colour.
Run: python3 landscape_stage2.py depth N [out.json]    the nodes within N moves of the initial position, with their pairs
     python3 landscape_stage2.py ids FIRST LAST [out.json]   the nodes with ids FIRST to LAST, with their pairs
     python3 landscape_stage2.py walk "wa3 wa4" xbq          follows a route from the initial position and says what it reaches
  The whole network is far too large to store, so the file holds whatever part is asked for. Ids are handed
  out by a breadth first walk, so listing a range of ids costs the walk up to it (every node met on the way is
  held in memory, which limits a run to some millions of nodes). The walk goes on only until id LAST has been
  handed out, so a node it has not expanded by then is written with its id only. That includes the deeper
  stage 1 ids (below 5184), which the walk meets only at the depth where they sit: for the early nodes
  use `depth`.
"""
import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "landscape_stage1"))
import build_landscape_stage1 as s1

FILES = "abcdefgh"
OTHER = {"w": "b", "b": "w"}
EXIT_NAMES = [n for n, _ in s1.EXITS]
EXIT_MOST = dict(s1.EXITS)
HOME = {"w": frozenset((f, 2) for f in range(8)), "b": frozenset((f, 7) for f in range(8))}


def sq(f, r): return FILES[f] + str(r)
def at(s): return (FILES.index(s[0]), int(s[1]))


def is_step(e):                                     # wa3, ba6
    return e[0] in "wb" and "x" not in e and len(e) == 3


def apply_move(state, events):
    """The rule that gives a node its identity: the boundary reached when the events of one move are
    applied to a boundary. state = (taken, white pawns, black pawns, ep) where taken counts the pieces
    gone (one number per exit of stage 1) and ep is None or (colour, file) of the pawn that just stepped."""
    taken, wp, bp, ep = state
    taken, pawns = list(taken), {"w": set(wp), "b": set(bp)}
    for e in events:
        if e[0] == "x":
            if e[2] == "p":                                       # xbpc3: that black pawn is captured
                pawns[e[1]].remove(at(e[3:]))
            else:                                                 # xwq: a piece is captured
                taken[EXIT_NAMES.index(e)] += 1
        elif "x" in e:                                            # wb2xc3: leaves b2, lands on c3
            a, b = e[1:].split("x")
            pawns[e[0]].remove(at(a)); pawns[e[0]].add(at(b))
        else:                                                     # wa3: arrives from the square behind it
            c, (f, r) = e[0], at(e[1:])
            pawns[c].remove((f, r - 1 if c == "w" else r + 1)); pawns[c].add((f, r))
    new_ep = None
    if len(events) == 2 and all(is_step(e) for e in events) and events[0][:2] == events[1][:2]:
        c, (f, r) = events[1][0], at(events[1][1:])               # a two-square step
        if any((f + df, r) in pawns[OTHER[c]] for df in (-1, 1)):
            new_ep = (c, f)
    return (tuple(taken), frozenset(pawns["w"]), frozenset(pawns["b"]), new_ep)


ROOT = ((0,) * len(EXIT_NAMES), HOME["w"], HOME["b"], None)


def children(state):
    """Every theoretically possible navigation out of a boundary, as (events, resulting boundary)."""
    taken, wp, bp, ep = state
    pawns = {"w": wp, "b": bp}
    out = []

    def put(events):
        out.append((events, apply_move(state, events)))

    def can(code):
        return taken[EXIT_NAMES.index(code)] < EXIT_MOST[code]

    for code in EXIT_NAMES:                                     # a piece captures a piece
        if can(code):
            put([code])
    for c in "wb":                                              # a piece captures a pawn
        for s in sorted(pawns[c]):
            put(["x%sp%s" % (c, sq(*s))])
    for c in "wb":
        d, start = (1, 2) if c == "w" else (-1, 7)
        mine, theirs = pawns[c], pawns[OTHER[c]]
        for s in sorted(mine):
            f, r = s
            for steps in (1, 2):                                # a step; a two-square step is two events
                if steps == 2 and r != start:
                    continue
                path = [(f, r + d * j) for j in range(1, steps + 1)]
                if any(not (2 <= p[1] <= 7) or p in mine or p in theirs for p in path):
                    continue                                    # the last rank is promotion: not stage 2
                put([c + sq(*p) for p in path])
            for df in (-1, 1):                                  # captures
                t = (f + df, r + d)
                if not (0 <= t[0] < 8 and 2 <= t[1] <= 7) or t in mine:
                    continue
                move = "%s%sx%s" % (c, sq(f, r), sq(*t))
                if t in theirs:
                    put([move, "x%sp%s" % (OTHER[c], sq(*t))])
                else:
                    for kind in "qldnr":
                        if kind in "ld" and (kind == "l") != ((t[0] + t[1]) % 2 == 0):
                            continue                            # a bishop stands only on its own colour
                        code = "x%s%s" % (OTHER[c], kind)
                        if can(code):
                            put([move, code])
        if ep and ep[0] == OTHER[c]:                            # en passant
            ef = ep[1]
            erank = 5 if c == "w" else 4
            for df in (-1, 1):
                if 0 <= ef + df < 8 and (ef + df, erank) in mine:
                    put(["%s%sx%s" % (c, sq(ef + df, erank), sq(ef, erank + d)), "x%sp%s" % (OTHER[c], sq(ef, erank))])
    return out


def build(depth=None, first=None, last=None):
    """Walk the network breadth first from the root, handing out ids, and list the pairs of the nodes asked for.
    depth: every node fewer than `depth` moves from the root has its pairs listed.
    first, last: the nodes whose ids are first..last have their pairs listed; the walk goes on until id `last`
    has been handed out and every node met so far in that range has been expanded."""
    ids1, _ = s1.build()                                        # stage 1 ids, kept as they are
    ids = {(t, HOME["w"], HOME["b"], None): i for t, i in ids1.items()}
    next_id = len(ids1)
    order, level, pairs = [ROOT], {ROOT: 0}, {}

    def expand(state):
        nonlocal next_id
        pairs[state] = []
        for events, child in children(state):
            if child not in ids:
                ids[child] = next_id; next_id += 1
            if child not in level:
                level[child] = level[state] + 1; order.append(child)
            pairs[state].append((" ".join(events), ids[child]))

    pos = 0
    if depth is not None:
        while pos < len(order):
            if level[order[pos]] < depth:
                expand(order[pos])
            pos += 1
    else:
        while pos < len(order) and next_id <= last:
            expand(order[pos]); pos += 1
        stop = max((i for i, st in enumerate(order) if first <= ids[st] <= last), default=-1)
        while pos <= stop:
            expand(order[pos]); pos += 1
        order = [st for st in order if first <= ids[st] <= last]
    return ids, order, pairs


def describe(state):
    taken, wp, bp, ep = state
    gone = [n for n, k in zip(EXIT_NAMES, taken) for _ in range(k)]
    return {"pieces taken": gone or "none",
            "white pawns": " ".join(sq(*s) for s in sorted(wp, key=lambda s: (s[1], s[0]))),
            "black pawns": " ".join(sq(*s) for s in sorted(bp, key=lambda s: (s[1], s[0]))),
            "en passant": "none" if ep is None else "%s pawn on file %s just stepped" % (ep[0], FILES[ep[1]])}


def usage():
    sys.exit("usage: python3 landscape_stage2.py depth N [out.json]\n"
             "       python3 landscape_stage2.py ids FIRST LAST [out.json]\n"
             "       python3 landscape_stage2.py walk EVENTS... (each argument is one move, e.g. \"wa3 wa4\")")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        usage()
    if args[0] == "walk":
        state = ROOT
        for step in args[1:]:
            state = apply_move(state, step.split())
            print("after %-14s" % step, describe(state))
        sys.exit()
    if args[0] == "depth" and len(args) >= 2:
        depth, first, last, rest = int(args[1]), None, None, args[2:]
        what = "the first %d moves from the initial position" % depth
    elif args[0] == "ids" and len(args) >= 3:
        depth, first, last, rest = None, int(args[1]), int(args[2]), args[3:]
        what = "the nodes with ids %d to %d" % (first, last)
    else:
        usage()
    ids, order, pairs = build(depth, first, last)
    out = rest[0] if rest else "landscape_stage2.json"
    lines = []
    for state in sorted(order, key=lambda st: ids[st]):
        i = ids[state]
        lines.append("    " + json.dumps({"id": i, "to": [[e, c] for e, c in pairs[state]]} if state in pairs else {"id": i}))
    if first is not None:                                         # stage 1 ids in the range that the walk has not reached
        met = {ids[st] for st in order}
        lines += ["    " + json.dumps({"id": i}) for i in range(first, min(last, len(s1.build()[0]) - 1) + 1) if i not in met]
        lines.sort(key=lambda l: json.loads(l)["id"])
    with open(out, "w") as f:
        f.write('{\n  "about": "Boundary landscape, stage 2 (pawn moves, captures and en passant; no promotion): %s. A node is an id (the initial position is 0) and its pairs: [events of one move, child id]. Ids 0 to 5183 are the stage 1 nodes. A node written without a to-list has its pairs left out of this listing.",\n' % what)
        f.write('  "nodes": [\n' + ",\n".join(lines) + '\n  ]\n}\n')
    print("wrote %s: %d nodes (%d with pairs listed), %d pairs" % (out, len(lines), sum(1 for l in lines if '"to"' in l), sum(len(pairs[st]) for st in order if st in pairs)))
