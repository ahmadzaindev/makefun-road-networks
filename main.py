"""32 Road Networks: multi-source shortest paths, least CPU.

Input /input/<id>.in: T maps; each map is "n m k", then k
dispatch-hub nodes, then m directed roads "u v w". Output one
line per map: reachable node count and the sum of shortest
distances from the nearest hub. Fast path: one C-speed int
parse of the whole file, adjacency as flat per-node lists of
(v, w) tuples, heap Dijkstra with every hot name bound local,
and a free answer when every node is already a hub.
"""

import os
from heapq import heapify, heappop, heappush

INF = 1 << 62


def solve(data):
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        k = next(it)
        hubs = [next(it) for _ in range(k)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it)
            v = next(it)
            w = next(it)
            adj[u].append((v, w))
        if k >= n:
            # Every node is a hub: all reachable, all distance 0.
            out.append(f"{n} 0")
            continue
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        heapify(heap)  # all hubs start at 0: one linear build
        seen = [False] * n
        push, pop = heappush, heappop
        reachable = 0
        total = 0
        while heap:
            d, u = pop(heap)
            if seen[u]:
                continue
            seen[u] = True
            reachable += 1
            total += d
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        out.append(f"{reachable} {total}")
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    lines = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out")
    with open(out, "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
