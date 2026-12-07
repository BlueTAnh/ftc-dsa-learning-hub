def duplicate(transactions):
    last_time = {}
    output = []
    for i, (t, card, amount) in enumerate(transactions):
        key = (card, amount)
        if key in last_time and t - last_time[key] <= 10:
            output.append(i)
        last_time[key] = t
    return output

transactions = [[0, "C1", 50000], [3, "C2", 50000], [8, "C1", 50000], [25, "C1", 50000], [30, "C1", 20000]]
print(duplicate(transactions))