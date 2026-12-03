with open("03i.txt") as f:
    board = [list(i.strip()) for i in f.readlines()]

h = len(board)
w = len(board[0])

corners = set()
for r in range(h):
    for c in range(w):
        if board[r][c] == "#":
            corners.add((r, c))

unique_squares = set()

corner_list = list(corners)
n = len(corner_list)

for i in range(n):
    r1, c1 = corner_list[i]
    for j in range(n):
        if i == j:
            continue
        r2, c2 = corner_list[j]
        
        dr = r2 - r1
        dc = c2 - c1
        
        r3 = r2 - dc
        c3 = c2 + dr
        r4 = r1 - dc
        c4 = c1 + dr
        
        if (r3, c3) in corners and (r4, c4) in corners:
            square = tuple(sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)]))
            unique_squares.add(square)

for sq in unique_squares:
    p1, p2, p3, p4 = sq
    
print(len(unique_squares))
