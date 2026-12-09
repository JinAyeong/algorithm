N, K = map(int, input().split())
arr = list(map(int, input().split()))
prefix_sum = [0] * N

for i in range(N):
    if i == 0:
        prefix_sum = arr[i]
    else:
        prefix_sum = arr[i] + prefix_sum[i-1]