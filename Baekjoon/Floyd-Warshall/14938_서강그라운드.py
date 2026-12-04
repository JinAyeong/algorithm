n, m, r = map(int, input().split())
item_count = list(map(int, input().split()))
dist = [[float('inf')] * (n+1) for _ in range(n+1)]

for i in range(1, n+1):
    dist[i][i] = 0

for _ in range(r):
    a, b, l = map(int, input().split())
    dist[a][b] = l
    dist[b][a] = l

for k in range(1, n+1):
    for i in range(1, n+1):
        for j in range(1, n+1):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

answer = 0

for i in range(1, n+1):
    cur_sum = sum(item_count[j-1] for j in range(1, n+1) if dist[i][j] <= m)
    answer = max(answer, cur_sum)

print(answer)