# Problem 1: Spending alerts
# Complexity: O(n)
def spending_alerts(spend, k, limit):
    total = sum(spend[:k])          # tổng cửa sổ đầu tiên
    alerts = 1 if total > limit else 0
    for i in range(k, len(spend)):
        total += spend[i] - spend[i - k]   # ngày i vào, ngày i-k ra
        if total > limit:
            alerts += 1
    return alerts


# Problem 2: Top-k merchants
# Complexity: O(n + u log u), u = số merchant khác nhau
def top_k_merchants(payments, k):
    counts = {}
    for name in payments:
        counts[name] = counts.get(name, 0) + 1

    # -count: nhiều nhất trước; name: hòa thì A -> Z
    ordered = sorted(counts, key=lambda name: (-counts[name], name))
    return ordered[:k]


# Problem 3: Lucky voucher pairs
# Complexity: O(n)
POWERS = [1 << e for e in range(22)]   # 1 .. 2^21, đủ phủ tổng tối đa 2,000,000

def lucky_pairs(values):
    seen = {}
    pairs = 0
    for x in values:
        for p in POWERS:
            pairs += seen.get(p - x, 0)   # chỉ đếm partner đứng trước x
        seen[x] = seen.get(x, 0) + 1      # thêm x SAU khi kiểm tra
    return pairs


if __name__ == "__main__":
    import random, time

    assert spending_alerts([100, 200, 300, 400, 0], 2, 450) == 2
    assert spending_alerts([50, 50, 50], 3, 150) == 0
    assert spending_alerts([500, 20, 900], 1, 100) == 2

    pay = ["Grab", "Shopee", "Grab", "Highlands", "Shopee", "Grab", "Tiki"]
    assert top_k_merchants(pay, 2) == ["Grab", "Shopee"]
    assert top_k_merchants(pay, 3) == ["Grab", "Shopee", "Highlands"]
    assert top_k_merchants(["Shopee", "Grab", "Grab", "Shopee"], 1) == ["Grab"]

    assert lucky_pairs([1, 3, 5, 7]) == 3
    assert lucky_pairs([1, 1, 1]) == 3
    assert lucky_pairs([2, 2, 6]) == 3

    # Kiểm tra với 100,000 phần tử
    n = 100_000
    t = time.time()
    spending_alerts([random.randint(0, 10**6) for _ in range(n)], 500, 10**8)
    top_k_merchants([f"m{random.randint(0, 5000)}" for _ in range(n)], 10)
    lucky_pairs([random.randint(1, 10**6) for _ in range(n)])
    print("PASS all, 100k tests in %.2fs" % (time.time() - t))
