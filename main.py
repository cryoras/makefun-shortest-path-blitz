import os
from heapq import heappop, heappush
from itertools import islice


def solve(data):
    # Pack each edge and heap entry into one integer with a 15-bit node suffix.
    # Group queries by source and stop Dijkstra when every distinct target settles.
    # Reuse distance storage with source stamps to avoid clearing N cells per search.
    values = iter(map(int, data.split()))
    n = next(values)
    m = next(values)
    q = next(values)
    if not m:
        return '\n'.join('0' if s == t else '-1' for s, t in zip(values, values)) + '\n'
    graph = [[] for _ in range(n)]
    for u, v, w in zip(*[islice(values, 3 * m)] * 3):
        graph[u].append((w << 15) | v)
    groups = {}
    answers = [-1] * q
    for i, (s, t) in enumerate(zip(values, values)):
        if s == t:
            answers[i] = 0
        elif graph[s]:
            if s in groups:
                groups[s].append((i << 15) | t)
            else:
                groups[s] = [(i << 15) | t]
    distance = [0] * n
    stamp = [0] * n
    for epoch, (s, queries) in enumerate(groups.items(), 1):
        targets = {query & 32767 for query in queries}
        distance[s] = s
        stamp[s] = epoch
        heap = [s]
        while heap:
            key = heappop(heap)
            u = key & 32767
            base = key - u
            if key != distance[u]:
                continue
            if u in targets:
                targets.remove(u)
                if not targets:
                    break
            for edge in graph[u]:
                v = edge & 32767
                nd = base + edge
                if stamp[v] != epoch or nd < distance[v]:
                    stamp[v] = epoch
                    distance[v] = nd
                    heappush(heap, nd)
        for query in queries:
            t = query & 32767
            if stamp[t] == epoch:
                answers[query >> 15] = distance[t] >> 15
    return '\n'.join(map(str, answers)) + '\n'


def main():
    name = next(name for name in os.listdir('/input') if name.endswith('.in'))
    with open('/input/' + name, 'rb') as source:
        result = solve(source.read())
    with open('/output/' + name[:-3] + '.out', 'w') as destination:
        destination.write(result)


if __name__ == '__main__':
    main()
