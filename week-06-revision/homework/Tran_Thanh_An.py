# Problem 1: Spending alerts
# Time: O(n)
def spending_alerts(spend, k, limit):
    spendSum = sum(spend[:k])
    alert = int(spendSum > limit)

    for i in range(k, len(spend)):
        spendSum += spend[i] - spend[i - k]
        if spendSum > limit:
            alert += 1

    return alert


# Problem 2: Top-k merchants
# Time: O(n + ulogu)
def top_k_merchants(payments, k):
    merchDict = {}

    for merchant in payments:
        merchDict[merchant] = merchDict.get(merchant, 0) + 1

    sortedDict = sorted(merchDict, key=lambda merchant: (-merchDict[merchant], merchant))

    return list(sortedDict)[:k]


# Problem 3: Lucky voucher pairs
# Time: O(n)
def count_lucky_pairs(values):
    total = 0
    seen = {}
    luckyNums = [2 ** i for i in range(1, 21)]

    for val in values:
        for luckyNum in luckyNums:
            need = luckyNum - val
            total += seen.get(need, 0)

        seen[val] = seen.get(val, 0) + 1

    return total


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
