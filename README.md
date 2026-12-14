# Minimum Vertex Cover: Fast Exact Graph Kernel

[![u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![Rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/gdd-sys/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![Reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/gdd-sys/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Bounty: https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

`main.py` (Python 3 standard library only) reads the batch from
`/input/<id>.in` and writes one exact minimum vertex cover size per graph
to `/output/<id>.out`.

Algorithm: minimum cover = k − maximum independent set, and an independent
set is a clique of the complement graph, so each graph is solved as a
maximum-clique branch and bound on the complement with bitset greedy
colouring bounds (Tomita-style MCS in bitset form, pure integer bit
operations). Sparse graphs are first relabelled by increasing degree,
which sharpens the colouring and yields a greedy independent set as the
initial incumbent; isolated vertices are dropped. Duplicate edges are
absorbed by the adjacency bitmasks.
