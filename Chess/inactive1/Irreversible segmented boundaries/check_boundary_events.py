#!/usr/bin/env python3
"""
Check and count for boundary_board_states_f_p_survey_boundary_identity.md. A check, not part of the program.

  1. The navigation events by stage (the file, section 3).
  2. Random legal games: for every legal move, the events of the move turn the boundary before into the
     boundary after, and "the boundary changed" is compared with the chess library's own rule for an
     irreversible move.
  3. A ceiling on the number of stage 3 boundaries, with its formulas checked by brute force on small cases.
  4. For one example, how many board states a boundary holds with a castling right and without it.
  5. Each layer's share of the bits of the ceiling.

Needs python-chess. Run: python3 check_boundary_events.py [games] [seed]     (default 300 games, seed 1)
"""
import collections, itertools, random, sys
from math import comb, log2
import chess

# ----------------------------------------------------------------------------------------------- 1. the events
# VARIABLE FRONT: how an event is written. The codes epwa, = and xcr are placeholders.
F, KINDS, OTHER = "abcdefgh", "qldnr", {"w": "b", "b": "w"}
CORNER = {"wks": chess.H1, "wqs": chess.A1, "bks": chess.H8, "bqs": chess.A8}


def light(f, r):
    return (f + r) % 2 == 0                                    # file 0..7, rank 1..8; a1 is dark


def event_list():
    sq = lambda f, r: F[f] + str(r)
    out = collections.OrderedDict()
    out["1 piece captured"] = ["x%s%s" % (c, k) for c in "wb" for k in KINDS]
    out["2 pawn captured"] = ["x%sp%s%d" % (c, f, r) for c in "wb" for f in F for r in range(2, 8)]
    out["2 pawn step"] = ["%s%s%d" % (c, f, r) for c in "wb" for f in F for r in (range(3, 8) if c == "w" else range(2, 7))]
    out["2 pawn capture"] = ["%s%sx%s" % (c, sq(f, r), sq(f + df, r + d))
                             for c, d, ranks in (("w", 1, range(2, 7)), ("b", -1, range(3, 8)))
                             for f in range(8) for r in ranks for df in (-1, 1) if 0 <= f + df < 8]
    out["2 en passant gained"] = ["ep%s%s" % (c, f) for c in "wb" for f in F]
    prom, take = [], []
    for c, last, behind in (("w", 8, 7), ("b", 1, 2)):
        pieces = lambda f: ["q", "l" if light(f, last) else "d", "n", "r"]
        prom += ["%s%s=%s" % (c, sq(f, last), p) for f in range(8) for p in pieces(f)]
        take += ["%s%sx%s=%s" % (c, sq(f, behind), sq(f + df, last), p)
                 for f in range(8) for df in (-1, 1) if 0 <= f + df < 8 for p in pieces(f + df)]
    out["3 promotion by step"] = prom
    out["3 promotion by capture"] = take
    out["3 castling right lost"] = ["xcr" + k for k in CORNER]
    return out


KNOWN = {e for v in event_list().values() for e in v}


# ----------------------------------------------------------------------------------------------- 2. the games
def col(c):
    return "w" if c == chess.WHITE else "b"


def kind(piece_type, s):
    if piece_type == chess.BISHOP:
        return "l" if light(chess.square_file(s), chess.square_rank(s) + 1) else "d"
    return {chess.QUEEN: "q", chess.KNIGHT: "n", chess.ROOK: "r"}[piece_type]


def enemy_pawn_beside(board, s, colour):
    f, r = chess.square_file(s), chess.square_rank(s)
    return any(0 <= f + d < 8 and board.piece_at(chess.square(f + d, r)) == chess.Piece(chess.PAWN, colour) for d in (-1, 1))


def boundary(board):
    """(piece counts, pawn squares, castling rights, en passant). Turn order is not tracked."""
    count = {(c, k): 0 for c in "wb" for k in KINDS}
    pawns = {"w": set(), "b": set()}
    for s, p in board.piece_map().items():
        if p.piece_type == chess.PAWN:
            pawns[col(p.color)].add(chess.square_name(s))
        elif p.piece_type != chess.KING:
            count[col(p.color), kind(p.piece_type, s)] += 1
    mask = board.clean_castling_rights()
    castle = {k for k, s in CORNER.items() if mask & chess.BB_SQUARES[s]}
    # VARIABLE FRONT: when en passant makes a boundary. Here: a two-square step with an enemy pawn beside.
    ep = None
    if board.ep_square is not None:
        mover = not board.turn
        s = board.ep_square + (8 if mover == chess.WHITE else -8)
        if enemy_pawn_beside(board, s, board.turn):
            ep = (col(mover), F[chess.square_file(s)])
    return count, pawns, castle, ep


def events_of(board, move, castle):
    c, o = col(board.turn), OTHER[col(board.turn)]
    a, b, pt = move.from_square, move.to_square, board.piece_type_at(move.from_square)
    name, ev, capture = chess.square_name, [], board.is_capture(move)
    if capture:
        if board.is_en_passant(move):
            ev.append("x%sp%s" % (o, name(chess.square(chess.square_file(b), chess.square_rank(a)))))
        elif board.piece_type_at(b) == chess.PAWN:
            ev.append("x%sp%s" % (o, name(b)))
        else:
            ev.append("x%s%s" % (o, kind(board.piece_type_at(b), b)))
    if pt == chess.PAWN:
        if move.promotion:
            k = kind(move.promotion, b)
            ev.append("%s%sx%s=%s" % (c, name(a), name(b), k) if capture else "%s%s=%s" % (c, name(b), k))
        elif capture:
            ev.append("%s%sx%s" % (c, name(a), name(b)))
        elif abs(b - a) == 16:
            ev += [c + name((a + b) // 2), c + name(b)]
            if enemy_pawn_beside(board, b, not board.turn):
                ev.append("ep%s%s" % (c, F[chess.square_file(b)]))
        else:
            ev.append(c + name(b))
    ev += ["xcr" + k for k in sorted(castle) if (pt == chess.KING and k[0] == c) or CORNER[k] in (a, b)]
    return ev


def apply(before, ev):
    """The boundary after one move's events. Fails if an event is not listed or lacks what it needs."""
    count, pawns, castle, _ = before
    count, pawns, castle, ep = dict(count), {k: set(v) for k, v in pawns.items()}, set(castle), None
    for e in ev:
        assert e in KNOWN, "not on the list: " + e
        if e.startswith("xcr"):
            castle.remove(e[3:])
        elif e.startswith("ep"):
            ep = (e[2], e[3])
        elif e[0] == "x":
            if e[2] == "p":
                pawns[e[1]].remove(e[3:])
            else:
                assert count[e[1], e[2]] > 0, "no such piece: " + e
                count[e[1], e[2]] -= 1
        else:
            c, (body, _, promo) = e[0], e[1:].partition("=")
            if "x" in body:
                a, b = body.split("x")
            else:
                b = body
                a = b[0] + str(int(b[1]) + (-1 if c == "w" else 1))
            assert b not in pawns["w"] and b not in pawns["b"], "square holds a pawn: " + e
            pawns[c].remove(a)
            if promo:
                count[c, promo] += 1
            else:
                pawns[c].add(b)
    return count, pawns, castle, ep


def games(n, seed):
    rng, tally = random.Random(seed), collections.Counter()
    seen = set()
    for _ in range(n):
        board = chess.Board()
        while not board.is_game_over() and board.ply() < 400:
            before, legal = boundary(board), list(board.legal_moves)
            for m in legal:                                    # every legal move of the position
                ev = events_of(board, m, before[2])
                library = board.is_irreversible(m)
                got = apply(before, ev)
                board.push(m)
                after = boundary(board)
                board.pop()
                assert got == after, (board.fen(), m.uci(), ev)
                seen.update(ev)
                tally["moves"] += 1
                if (after != before) == library:
                    tally["agree with library"] += 1
                else:                                          # the one expected kind of difference
                    assert before[3] is not None and not board.has_legal_en_passant(), (board.fen(), m.uci())
                    tally["en passant with no legal capture"] += 1
            w = [6 if board.is_zeroing(m) else 1 for m in legal]   # favour irreversible moves
            board.push(rng.choices(legal, w)[0])
    return tally, len(seen)


# ----------------------------------------------------------------------------------------------- 3. the ceiling
# VARIABLE FRONT: what is pruned. Nothing that chess cannot reach is removed beyond these needs:
#   pawns on ranks 2 to 7, one to a square; each piece beyond the initial set takes one missing pawn;
#   a castling right needs a rook of that colour; en passant needs the two squares behind free of pawns.
def materials(pawns):
    """piece sets (q, l, d, n, r) one side can hold with this many pawns still on the board."""
    start = (1, 1, 1, 2, 2)
    return [m for m in itertools.product(range(10), range(10), range(10), range(11), range(11))
            if sum(max(0, have - had) for have, had in zip(m, start)) <= 8 - pawns]


def rights(rooks):
    return {0: 1, 1: 3}.get(rooks, 4)                          # none; none or one of two; any of four


def placements(k, j):
    return comb(48, k) * comb(48 - k, j)


def ep_one_side(k, j):
    """pairs (pawn placement, en passant condition) for the side with k pawns having just stepped."""
    if k < 1 or j < 1:
        return 0
    total = 0
    for f in range(8):
        a = 1 if f in (0, 7) else 2                            # squares beside the pawn
        free, rest = 45, k - 1                                 # 48 less the pawn's square and the two behind
        all_ = comb(free, rest) * comb(free - rest, j)
        none = sum(comb(a, i) * comb(free - a, rest - i) * comb(free - rest - (a - i), j) for i in range(0, min(a, rest) + 1))
        total += all_ - none
    return total


def brute_ep(k, j):
    squares = [(f, r) for f in range(8) for r in range(2, 8)]
    total = 0
    for w in itertools.combinations(squares, k):
        ws = set(w)
        for b in itertools.combinations([s for s in squares if s not in ws], j):
            bs = set(b)
            for mine, theirs, reached, d in ((ws, bs, 4, 1), (bs, ws, 5, -1)):
                for (f, r) in mine:
                    if r == reached and not any(p in ws or p in bs for p in ((f, r - d), (f, r - 2 * d))) \
                            and ((f - 1, r) in theirs or (f + 1, r) in theirs):
                        total += 1
    return total


def ceiling(start_only=False):
    sets = [materials(8 if start_only else k) for k in range(9)]   # with 8 pawns assumed, nothing exceeds the start
    plain = [len(s) for s in sets]
    with_rights = [sum(rights(m[4]) for m in s) for s in sets]
    base = sum(plain[k] * plain[j] * placements(k, j) for k in range(9) for j in range(9))
    castled = sum(with_rights[k] * with_rights[j] * placements(k, j) for k in range(9) for j in range(9))
    full = sum(with_rights[k] * with_rights[j] * (placements(k, j) + ep_one_side(k, j) + ep_one_side(j, k))
               for k in range(9) for j in range(9))
    return plain, base, castled, full


# ----------------------------------------------------------------------------------------------- 4. one example
def board_states(pieces_fixed, free, castling):
    """legal board states, both sides to move, with some pieces fixed and the others on any square."""
    n = 0
    for squares in itertools.permutations([s for s in chess.SQUARES if s not in pieces_fixed], len(free)):
        for turn in (chess.WHITE, chess.BLACK):
            b = chess.Board(None)
            for s, p in pieces_fixed.items():
                b.set_piece_at(s, p)
            for s, p in zip(squares, free):
                b.set_piece_at(s, p)
            b.turn = turn
            if castling:
                b.castling_rights = chess.BB_A1
            if b.status() == chess.STATUS_VALID:
                n += 1
    return n


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1

    print("1. events")
    stage = collections.Counter()
    for name, v in event_list().items():
        stage[name[0]] += len(v)
        print("   stage %-26s %4d" % (name, len(v)))
    print("   by stage: %s | in all %d" % (dict(stage), len(KNOWN)))

    tally, met = games(n, seed)
    print("2. %d random games, seed %d: %s | events met %d of %d" % (n, seed, dict(tally), met, len(KNOWN)))

    for k, j in ((1, 1), (2, 1), (2, 2)):
        assert brute_ep(k, j) == ep_one_side(k, j) + ep_one_side(j, k), (k, j)
    plain, base, castled, full = ceiling()
    assert plain[0] == 9160                                    # the landscape file's pawnless count, section 5 item 2
    print("3. ceiling on stage 3 boundaries (formulas agree with brute force)")
    for label, v in (("pieces and pawns", base), ("with castling rights", castled), ("with en passant too", full)):
        print("   %-22s %.4e   %d bits to number" % (label, v, (v - 1).bit_length()))
    print("   castling multiplies by %.2f, en passant by %.4f" % (castled / base, full / castled))
    print("   share carrying a castling right or en passant: %.3f" % (1 - base / full))
    stage2 = 5184 * sum(placements(k, j) for k in range(9) for j in range(9))
    print("   for comparison, stage 2 pieces and pawns, one pawn to a square: %.2e" % stage2)
    none_beyond = ceiling(start_only=True)[3]
    print("   with no piece beyond the starting set: %.2e | share that exists only through promotion: %.3f"
          % (none_beyond, 1 - none_beyond / full))

    K, R, k = chess.Piece(chess.KING, True), chess.Piece(chess.ROOK, True), chess.Piece(chess.KING, False)
    without = board_states({}, [K, R, k], False)
    with_right = board_states({chess.E1: K, chess.A1: R}, [k], True)
    print("4. king and rook against king: %d board states without the right, %d with white's queen side right (1 in %d)"
          % (without, with_right, round(without / with_right)))

    # Layers multiply, so their bits add. Piece captures: what one side can hold with nothing beyond the start.
    pawns_only = sum(placements(k, j) for k in range(9) for j in range(9))
    captures_only = len(materials(8)) ** 2
    assert pawns_only * captures_only == stage2
    print("5. bits of the ceiling by layer, in this order")
    steps = (("pawn moves and pawn captures", pawns_only), ("piece captures", stage2), ("promotion", base),
             ("castling rights", castled), ("en passant", full))
    before = 1
    for label, v in steps:
        print("   %-30s %6.2f   total %6.2f   count multiplied by %.4g" % (label, log2(v / before), log2(v), v / before))
        before = v
    castled_first = ceiling(start_only=True)[2]
    print("   castling before promotion: castling %.2f, then promotion %.2f"
          % (log2(castled_first / stage2), log2(castled / castled_first)))


if __name__ == "__main__":
    main()
