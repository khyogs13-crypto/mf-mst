"""Minimum spanning tree solver (Kruskal + union-find).

Reads one undirected weighted graph from /input/<id>.in and writes the
total weight of its minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out.

Input format: first line n m, then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and repeated edges may occur. The answer can
exceed 2**63, so all arithmetic is exact Python integers.

For local testing the input and output paths may be given on the
command line:  python3 main.py <input.in> <output.out>
"""

import os
import sys


def solve(in_path, out_path):
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))

    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: cannot be connected.
        answer = -1
    else:
        # Edges as (weight, u, v) triples, built with C-speed slicing
        # instead of a Python loop over every line.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            # Find with path halving, inlined to avoid call overhead.
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    with open(out_path, "w") as fh:
        fh.write(str(answer))
        fh.write("\n")


def main():
    if len(sys.argv) > 2:
        in_path = sys.argv[1]
        out_path = sys.argv[2]
    else:
        in_dir = "/input"
        out_dir = "/output"
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
        name = names[0]
        in_path = os.path.join(in_dir, name)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        os.makedirs(out_dir, exist_ok=True)
    solve(in_path, out_path)


if __name__ == "__main__":
    main()
