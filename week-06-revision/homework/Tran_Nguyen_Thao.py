
def count_alerts(spend, k, limit):
    window_sum = sum(spend[:k])

    alerts = 0

    if window_sum > limit:
        alerts += 1
    for i in range(k, len(spend)):
        window_sum = window_sum - spend[i - k] + spend[i]
        if window_sum > limit:
            alerts += 1

    return alerts


spend = [100, 200, 300, 400, 0]
k = 2
limit = 450

print(count_alerts(spend, k, limit))
