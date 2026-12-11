
#Problem 1: Spending Alert
#Time: O(n), Space: O(1)
def spending_alerts(spend, k, limit):
    window_sum = sum(spend[:k])
    alerts = 0
    if window_sum > limit:
        alerts += 1
    for i in range(k, len(spend)):
        window_sum = window_sum - spend[i - k] + spend[i]
        if window_sum > limit:
            alerts += 1
    return alerts


#Problem 2: Top-K merchants
#Time: 
def top_k_merchants(payments, k):
    counts = {}
    for name in payments:
        counts[name] = counts.get(name, 0) + 1
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [name for name, _ in ranked[:k]]


#Problem 3: Lucky vouncher pairs 
#Time: Time O(n), Space: O(n)
def count_lucky_pairs(values):
    powers = []
    power = 1
    while power <= 2 * max(values):
        power.append(power)
        power += 2
    seen = {}
    pairs = 0
    for x in values: 
        for target in powers: 
            partner = target - x
            if partner in seen:
                pairs += seen[partner]
        seen[x] = seen.get(x, 0) + 1
    return pairs 


def check(name, got, expected):
    if got == expected:
        print("PASS ", name)
    else:
        print("FAIL ", name, "- got", got, "but expected", expected)


print("Problem 1: Spending alerts")
check("example 1", spending_alerts([100, 200, 300, 400, 0], 2, 450), 2)
check("example 2", spending_alerts([50, 50, 50], 3, 150), 0)
check("example 3", spending_alerts([500, 20, 900], 1, 100), 2)
check("whole list is one window", spending_alerts([100, 200, 300, 400, 0], 5, 1000), 0)

print()
print("Problem 2: Top-k merchants")
p = ["Grab", "Shopee", "Grab", "Highlands", "Shopee", "Grab", "Tiki"]
check("example 1", top_k_merchants(p, 2), ["Grab", "Shopee"])
check("example 2", top_k_merchants(p, 3), ["Grab", "Shopee", "Highlands"])
check("example 3", top_k_merchants(["Shopee", "Grab", "Grab", "Shopee"], 1), ["Grab"])
check("one merchant", top_k_merchants(["Tiki"], 1), ["Tiki"])

print()
print("Problem 3: Lucky voucher pairs")
check("example 1", count_lucky_pairs([1, 3, 5, 7]), 3)
check("example 2", count_lucky_pairs([1, 1, 1]), 3)
check("example 3", count_lucky_pairs([2, 2, 6]), 3)
check("big values", count_lucky_pairs([1000000, 48576, 1]), 1)
check("one voucher", count_lucky_pairs([5]), 0)
