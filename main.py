import os

# Translate grid bytes to a binary string: open cells ('.', 'S', 'E') -> '1',
# walls ('#') and the newline padding column -> '0'.
TABLE = bytes(49 if c in b".SE" else 48 for c in range(256))
# Scalar grid encoding: open cells become 0 so the neighbour test is a
# truthiness check; walls, newlines and the two visited marks stay nonzero.
OPEN0 = bytes(0 if c == 46 else c for c in range(256))


def solve_maze(raw, r, c):
    w = c + 1  # stride including the newline, which acts as a wall column
    size = r * w
    # Wide-open mazes go to the bitset search almost at once; mazes with
    # many walls (corridors, perfect mazes) stay scalar while the frontier
    # is narrow, because a bitset level costs the whole grid's bits while
    # a scalar level costs only its frontier cells. Either way the scalar
    # phase runs first: it ends a maze whose start or exit is sealed in a
    # small pocket without searching the rest of the grid.
    if raw.count(35) * 5 < r * c:  # under 20% walls
        th = 6
    else:
        th = size // 800
        if th < 6:
            th = 6
    grid = bytearray((b"#" * w + raw + b"#" * w).translate(OPEN0))
    s = grid.find(83)  # 'S'
    e = grid.find(69)  # 'E'
    grid[s] = 97  # visited from S
    grid[e] = 98  # visited from E
    qa = [s]
    qb = [e]
    ha = hb = 0
    da = db = 0
    ap_a = qa.append
    ap_b = qb.append
    while True:
        fa = len(qa) - ha
        fb = len(qb) - hb
        if not fa or not fb:
            return -1
        if fa > th and fb > th:
            break
        if fa <= fb:
            end = len(qa)
            while ha < end:
                p = qa[ha]
                ha += 1
                q = p - 1
                v = grid[q]
                if not v:
                    grid[q] = 97
                    ap_a(q)
                elif v == 98:
                    return da + db + 1
                q = p + 1
                v = grid[q]
                if not v:
                    grid[q] = 97
                    ap_a(q)
                elif v == 98:
                    return da + db + 1
                q = p - w
                v = grid[q]
                if not v:
                    grid[q] = 97
                    ap_a(q)
                elif v == 98:
                    return da + db + 1
                q = p + w
                v = grid[q]
                if not v:
                    grid[q] = 97
                    ap_a(q)
                elif v == 98:
                    return da + db + 1
            da += 1
        else:
            end = len(qb)
            while hb < end:
                p = qb[hb]
                hb += 1
                q = p - 1
                v = grid[q]
                if not v:
                    grid[q] = 98
                    ap_b(q)
                elif v == 97:
                    return da + db + 1
                q = p + 1
                v = grid[q]
                if not v:
                    grid[q] = 98
                    ap_b(q)
                elif v == 97:
                    return da + db + 1
                q = p - w
                v = grid[q]
                if not v:
                    grid[q] = 98
                    ap_b(q)
                elif v == 97:
                    return da + db + 1
                q = p + w
                v = grid[q]
                if not v:
                    grid[q] = 98
                    ap_b(q)
                elif v == 97:
                    return da + db + 1
            db += 1
    # Both frontiers are wide: continue from the S side as a bitset BFS.
    # qa holds every S-visited cell; its tail from ha is the frontier.
    open_bits = int(raw.translate(TABLE), 2)
    base = size - 1 + w
    visited = 0
    for p in qa:
        visited |= 1 << (base - p)
    frontier = 0
    for p in qa[ha:]:
        frontier |= 1 << (base - p)
    target = 1 << (base - e)
    unvisited = open_bits ^ visited
    dist = da
    while True:
        frontier = ((frontier << 1) | (frontier >> 1)
                    | (frontier << w) | (frontier >> w)) & unvisited
        unvisited ^= frontier
        dist += 1
        if frontier & target:
            return dist
        if not frontier:
            return -1


def solve(data):
    nl = data.find(b"\n")
    t = int(data[:nl])
    pos = nl + 1
    out = []
    for _ in range(t):
        nl = data.find(b"\n", pos)
        sp = data.find(b" ", pos, nl)
        r = int(data[pos:sp])
        c = int(data[sp + 1:nl])
        pos = nl + 1
        size = r * (c + 1)
        out.append(str(solve_maze(data[pos:pos + size], r, c)))
        pos += size
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
