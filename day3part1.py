with open("03i.txt") as f:
    board = [list(i.strip()) for i in f.readlines()]

def check_squares(board, i, j):
    total = 0
    for d in range(1, min(len(board) - i, len(board[0]) - j)):
        if board[i+d][j] == "#" and board[i+d][j+d] == "#" and board[i][j+d] == "#":
            total += 1
    return total

t = 0
for i in range(len(board)):
    for j in range(len(board[0])):
        if board[i][j] == "#":
            t += check_squares(board, i, j)

print(t)
