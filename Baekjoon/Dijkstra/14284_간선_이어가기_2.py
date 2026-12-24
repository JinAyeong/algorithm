'''
정점 n개, 0개의 간선으로 이루어진 그래프
m개의 가중치 간선의 정보가 있는 간선 리스트
'''

from heapq import heappop, heappush

n, m = map(int, input().split())
edges = [[] for _ in range(n+1)]
visited = [float('inf')] * (n+1)

for _ in range(m):

    a, b, c = map(int, input().split())
    edges[a].append((c, b))
    edges[b].append((c, a))

s, t = map(int, input().split())
visited[s] = 0

heap = [(0, s)]
answer = float('inf')

while heap:

    cur_d, cur_n = heappop(heap)

    if cur_n == t:
        answer = cur_d
        break

    for weight, next_n in edges[cur_n]:

        next_d = cur_d + weight

        if next_d >= visited[next_n]:
            continue

        visited[next_n] = next_d
        heappush(heap, (next_d, next_n))

print(answer)