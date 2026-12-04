def is_valid(bc, l):
    return all(len({c for i, c in enumerate(bc) if i % l == r and c != '?'}) <= 1 for r in range(l))

with open("04i.txt") as f:
    bcs = [list(line.strip()) for line in f if line.strip()]

total = 0
for bc in bcs:
    un_char = set(bc)
    cur_len = len(un_char) - 1 if '?' in un_char else len(un_char)
    
    if cur_len == 0:
        total += 1
        continue

    while not is_valid(bc, cur_len):
        cur_len += 1
    
    total += cur_len

print(total)
