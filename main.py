import os

# Translate grid bytes to a binary string: open cells ('.', 'S', 'E') -> '1',
# walls ('#') and the newline padding column -> '0'.
TABLE = bytes(49 if c in b".SE" else 48 for c in range(256))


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
        w = c + 1  # stride including the newline, which acts as a wall column
        size = r * w
        grid = data[pos:pos + size]
        pos += size
        s = grid.find(83)  # 'S'
        e = grid.find(69)  # 'E'
        open_bits = int(grid.translate(TABLE), 2)
        frontier = 1 << (size - 1 - s)
        target = 1 << (size - 1 - e)
        unvisited = open_bits ^ frontier
        dist = 0
        ans = -1
        while frontier:
            if frontier & target:
                ans = dist
                break
            frontier = ((frontier << 1) | (frontier >> 1)
                        | (frontier << w) | (frontier >> w)) & unvisited
            unvisited ^= frontier
            dist += 1
        out.append(str(ans))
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
