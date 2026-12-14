import os

BIT = [1 << i for i in range(40)]


def cover(n, adj):
    """Exact minimum vertex cover size.

    cover = k - (maximum independent set), and an independent set of the
    graph is a clique of the complement, so this is a maximum-clique
    branch and bound on the complement: greedy colouring of the remaining
    vertices (bitset colour classes) gives the upper bound, branching
    takes vertices in reverse colour order (Tomita-style MCS, bitset form).
    Sparse graphs are first relabelled by increasing degree, which makes
    the colouring pick low-degree vertices first and gives a cheap greedy
    independent set as the initial incumbent.
    """
    degs = [a.bit_count() for a in adj]
    verts = [v for v in range(n) if degs[v]]
    k = len(verts)
    if k == 0:
        return 0
    best = 0
    if sum(degs) <= 8 * n:
        verts.sort(key=degs.__getitem__)
        pos = [0] * n
        for i, v in enumerate(verts):
            pos[v] = i
        nadj = [0] * k
        for i, v in enumerate(verts):
            m = adj[v]
            nm = 0
            while m:
                b = m & -m
                nm |= BIT[pos[b.bit_length() - 1]]
                m ^= b
            nadj[i] = nm
        adj = nadj
        # Greedy independent set in degree order: initial incumbent.
        taken = 0
        for v in range(k):
            if not adj[v] & taken:
                best += 1
                taken |= BIT[v]
    elif k < n:
        pos = [0] * n
        for i, v in enumerate(verts):
            pos[v] = i
        nadj = [0] * k
        for i, v in enumerate(verts):
            m = adj[v]
            nm = 0
            while m:
                b = m & -m
                nm |= BIT[pos[b.bit_length() - 1]]
                m ^= b
            nadj[i] = nm
        adj = nadj

    full = (1 << k) - 1
    cadj = [full ^ adj[v] ^ BIT[v] for v in range(k)]

    def expand(r, p):
        nonlocal best
        order = []
        bounds = []
        oa = order.append
        ba = bounds.append
        rest = p
        color = 0
        while rest:
            color += 1
            avail = rest
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                oa(v)
                ba(color)
                rest ^= b
                avail &= ~(cadj[v] | b)
        for i in range(len(order) - 1, -1, -1):
            if r + bounds[i] <= best:
                return
            v = order[i]
            new_p = p & cadj[v]
            if new_p:
                expand(r + 1, new_p)
            elif r + 1 > best:
                best = r + 1
            p ^= BIT[v]

    expand(0, full)
    return k - best


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = list(map(int, f.read().split()))
    out = []
    i = 1
    bit = BIT
    for _ in range(data[0]):
        n = data[i]
        m = data[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = data[i]
            v = data[i + 1]
            i += 2
            adj[u] |= bit[v]
            adj[v] |= bit[u]
        out.append(str(cover(n, adj)))
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out) + "\n")


main()
