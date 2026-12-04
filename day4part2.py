import itertools

def is_valid(bc, length):
    return all(len({c for i, c in enumerate(bc) if i % length == r and c != '?'}) <= 1 for r in range(length))

with open("04i.txt") as f:
    bc = list(itertools.chain.from_iterable(line.strip() for line in f if line.strip()))

un_char = set(bc)
cur_len = len(un_char) - 1 if '?' in un_char else len(un_char)

while not is_valid(bc, cur_len):
    cur_len += 1

print(cur_len)
