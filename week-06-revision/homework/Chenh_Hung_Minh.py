# DSA Learning Hub - Week 6 Homework starter
# 1. Copy this file into week-06-revision as your_name.py.
# 2. Write the code inside each function (replace "pass").
# 3. Run the file. Keep going until every test prints PASS.

# Problem 1: Spending alerts
# Time: O(?)
def spending_alerts(spend, k, limit):
    curr, counter = 0, 0
    for i in range(k):
        curr += spend[i]
    if curr > limit:
        counter += 1

    left = 0
    for i in range(k, len(spend)):
        curr = curr - spend[left] + spend[i]
        if curr > limit:
            counter += 1
        left += 1

    return counter


# Problem 2: Top-k merchants
# Time: O(?)
def top_k_merchants(payments, k):
    hash_map = {}
    for p in payments:
        hash_map[p] = hash_map.get(p, 0) + 1

    sorted_merchants = sorted(hash_map.keys(), key=lambda m: (-hash_map[m], m))
    return sorted_merchants[:k]


# Problem 3: Lucky voucher pairs
# Time: O(?)
def count_lucky_pairs(values):
    max_sum = max(values) * 2 if values else 0

    powers = []
    i = 1
    while i <= max_sum:
        powers.append(i)
        i *= 2

    counter = 0
    seen = {}
    for val in values:
        for power in powers:
            counter += seen.get((power-val), 0)
        seen[val] = seen.get(val, 0) + 1
    return counter


# Test cases (do not change)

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
