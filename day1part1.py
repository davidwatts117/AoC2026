with open("01t.txt") as f:
    data = [int(i) for i in f.readlines()]

counts = {}
for num in data:
    counts[num] = data.count(num)

best = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]
print(best[0][0]*best[1][0]*best[2][0])
