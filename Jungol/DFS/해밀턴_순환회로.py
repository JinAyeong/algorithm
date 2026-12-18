N = int(input())
costs = [list(map(int, input().split())) for _ in range(N)]

answer = float('inf')
visited = [False] * N

def dfs(i, cur_sum, cur_node):
    global answer

    if i == N:
        answer = min(answer, cur_sum)
        return

    if cur_sum > answer:
        return

    for j in range(N):
        if visited[j]:
            continue
        
        visited[j] = True
        dfs(i+1, cur_sum + costs[cur_node][j], j)
        visited[j] = False

for s in range(N):
    visited[s] = True
    dfs(1, 0, s)
    visited[s] = False

print(answer)