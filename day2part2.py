with open("02i.txt") as f:
    inst = list(f.read().strip())

sort_by = "rvbgyo"
inst = sorted(inst, key=sort_by.index)

cols = "roygbv"
nums = {
    "r" : 1,
    "o" : 2,
    "y" : 3,
    "g" : 4,
    "b" : 5,
    "v" : 6,
}

cur = "r"
total = 0
for ins in inst:
    total += (nums[ins] - nums[cur] - 1) % 6 + 1
    cur = ins

print(total)
