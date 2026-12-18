N = int(input())
costs = [list(map(int, input().split())) for _ in range(N)]

answer = float('inf')
visited = [False] * N

def dfs(i, cur_sum, cur_node, start):
    global answer

    if i == N:
        if costs[cur_node][start] == 0:
            return
        cur_sum = cur_sum + costs[cur_node][start]
        answer = min(answer, cur_sum)
        return

    if cur_sum > answer:
        return

    for j in range(N):
        if visited[j] or costs[cur_node][j] == 0:
            continue
        
        visited[j] = True
        dfs(i+1, cur_sum + costs[cur_node][j], j, start)
        visited[j] = False

for s in range(N):
    visited[s] = True
    dfs(1, 0, s, s)
    visited[s] = False

print(answer)