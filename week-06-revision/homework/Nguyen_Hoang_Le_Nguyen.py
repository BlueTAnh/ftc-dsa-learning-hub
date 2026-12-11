# DSA Learning Hub - Week 6 Homework starter
# 1. Copy this file into week-06-revision as your_name.py.
# 2. Write the code inside each function (replace "pass").
# 3. Run the file. Keep going until every test prints PASS.


# Problem 1: Spending alerts
# Time: O(n)
def spending_alerts(spend, k, limit):
    total = sum(spend[:k])
    alerts = 1 if total > limit else 0

    for i in range(k, len(spend)):
        total += spend[i] - spend[i - k]
        if total > limit:
            alerts += 1
    return alerts


# Problem 2: Top-k merchants
# Time: O(n + u log u)
def top_k_merchants(payments, k):
    counts = {}
    for name in payments:
        counts[name] = counts.get(name, 0) + 1

    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))

    return [name for name, _ in ranked[:k]]


# Problem 3: Lucky voucher pairs
# Time: O(n * 22) = O(n)
def lucky_pairs(values):
    powers = [1 << e for e in range(1, 22)]
    seen = {} 
    pairs = 0
    for x in values:
        for p in powers:
            partner = p - x
            if partner >= 1:
                pairs += seen.get(partner, 0)
        seen[x] = seen.get(x, 0) + 1
    return pairs


# Tests
def check(name, got, expected):
    if got == expected:
        print("PASS", name)
    else:
        print("FAIL", name, f"(got {got}, expected {expected})")


if __name__ == "__main__":
    import time

    # Problem 1
    check("P1 ex1", spending_alerts([100, 200, 300, 400, 0], 2, 450), 2)
    check("P1 ex2", spending_alerts([50, 50, 50], 3, 150), 0)
    check("P1 ex3", spending_alerts([500, 20, 900], 1, 100), 2)

    # Problem 2
    pay = ["Grab", "Shopee", "Grab", "Highlands", "Shopee", "Grab", "Tiki"]
    check("P2 ex1", top_k_merchants(pay, 2), ["Grab", "Shopee"])
    check("P2 ex2", top_k_merchants(pay, 3), ["Grab", "Shopee", "Highlands"])
    check("P2 ex3", top_k_merchants(["Shopee", "Grab", "Grab", "Shopee"], 1), ["Grab"])

    # Problem 3
    check("P3 ex1", lucky_pairs([1, 3, 5, 7]), 3)
    check("P3 ex2", lucky_pairs([1, 1, 1]), 3)
    check("P3 ex3", lucky_pairs([2, 2, 6]), 3)
