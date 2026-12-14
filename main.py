import os


def mis(adj, mask):
    # Exact maximum independent set size on the induced subgraph `mask`.
    # Vertices of degree <= 1 are always taken; otherwise branch on a
    # maximum-degree vertex (take it, or drop it).
    taken = 0
    while mask:
        # Scan for a low-degree vertex and the maximum-degree vertex.
        m = mask
        best_v = -1
        best_d = -1
        low_v = -1
        while m:
            b = m & -m
            v = b.bit_length() - 1
            d = (adj[v] & mask).bit_count()
            if d <= 1:
                low_v = v
                break
            if d > best_d:
                best_d = d
                best_v = v
            m ^= b
        if low_v >= 0:
            taken += 1
            mask &= ~(adj[low_v] | (1 << low_v))
            continue
        b = 1 << best_v
        take = 1 + mis(adj, mask & ~(adj[best_v] | b))
        drop = mis(adj, mask ^ b)
        return taken + (take if take > drop else drop)
    return taken


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = list(map(int, f.read().split()))
    out = []
    i = 1
    for _ in range(data[0]):
        n = data[i]
        m = data[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = data[i]
            v = data[i + 1]
            i += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(n - mis(adj, (1 << n) - 1)))
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out) + "\n")


main()
