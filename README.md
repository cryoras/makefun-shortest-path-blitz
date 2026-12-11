# Shortest Path Blitz

[![make.fun LIVE](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Live rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/cryoras/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Live reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/cryoras/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest distances on a directed graph, written for Python 3.13 using only the standard library.

## Algorithm

Parse bytes with `split` and `map(int, ...)`. Store outgoing edges as integers `(weight << 15) | destination` in adjacency lists. Group queries by source, deduplicate their targets, and run Dijkstra once per source. Stop when all requested targets settle; otherwise exhaust the reachable graph. Repeated query pairs reuse the same search. Queries from a node to itself return zero immediately; sources without outgoing edges need no search. An edgeless case skips graph and heap allocation entirely.

Heap entries and stored distances use `(distance << 15) | node`. Subtracting the current node from its heap entry and adding a packed edge directly constructs the next heap entry, with no floating point. Python integers preserve answers beyond 2^53. A stamp array reuses distance storage across sources without an O(N) reset per source. Strict improvement handles parallel edges, self-loops and zero-weight cycles.

For source s, let V_s and E_s be its reachable nodes and outgoing edges. Time is O(N + M + Q + sum_s (V_s + E_s) log(2 + E_s)); early stopping can reduce it. Space is O(N + M + Q). The stipulated total reach bounds the searches. A binary heap accommodates the full weight range without bucket allocation; reverse searches could explore regions outside that reach bound.

## Run

Place the single case at `/input/<id>.in`, ensure `/output` exists, then run:

```sh
python3.13 main.py
```

The program writes `/output/<id>.out`, one exact integer per query, or `-1` for unreachable targets. It does not read stdin, print answers, use network, or require dependencies.

Built for make.fun

SPDX-License-Identifier: MIT
