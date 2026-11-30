from collections import deque

n, m = map(int, input().split())
adjl = [[] for _ in range(n+1)]

for _ in range(m):

    a, b = map(int, input().split())
    adjl[a].append(b)
    adjl[b].append(a)

visited = [False] * (n+1)

def bfs(j):

    q = deque([j])
    visited[j] = True

    while q:
        cur = q.popleft()
        
        for next in adjl[cur]:
            if not visited[next]:
                visited[next] = True
                q.append(next)

answer = 0

for i in range(1, n+1):
    if not visited[i]:
        answer += 1
        bfs(i)

print(answer)