import tkinter as tk
from tkinter import messagebox
import copy

def check_winner(board, player):
    # Rows, columns, diagonals
    for i in range(3):
        if all([board[i][j] == player for j in range(3)]):
            return True
        if all([board[j][i] == player for j in range(3)]):
            return True
    if all([board[i][i] == player for i in range(3)]) or \
       all([board[i][2-i] == player for i in range(3)]):
        return True
    return False

def is_full(board):
    return all(board[i][j] != "" for i in range(3) for j in range(3))

def minimax(board, depth, is_max):
    if check_winner(board, "O"):
        return 10 - depth
    if check_winner(board, "X"):
        return depth - 10
    if is_full(board):
        return 0

    if is_max:
        best_score = -float('inf')
        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = ""
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = ""
                    best_score = min(score, best_score)
        return best_score

def computer_move():
    best_score = -float('inf')
    move = None
    temp_board = [[buttons[i][j]["text"] for j in range(3)] for i in range(3)]
    for i in range(3):
        for j in range(3):
            if temp_board[i][j] == "":
                temp_board[i][j] = "O"
                score = minimax(temp_board, 0, False)
                temp_board[i][j] = ""
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        i, j = move
        buttons[i][j]["text"] = "O"
        if check_winner([[buttons[x][y]["text"] for y in range(3)] for x in range(3)], "O"):
            messagebox.showinfo("Game Over", "💻 Computer wins!")
            disable_all_buttons()
        elif is_full([[buttons[x][y]["text"] for y in range(3)] for x in range(3)]):
            messagebox.showinfo("Game Over", "😅 It's a draw!")

def clicked(row, col):
    if buttons[row][col]["text"] == "":
        buttons[row][col]["text"] = "X"
        board_now = [[buttons[i][j]["text"] for j in range(3)] for i in range(3)]
        if check_winner(board_now, "X"):
            messagebox.showinfo("Game Over", "🎉 You win!")
            disable_all_buttons()
        elif is_full(board_now):
            messagebox.showinfo("Game Over", "😅 It's a draw!")
        else:
            computer_move()

def disable_all_buttons():
    for i in range(3):
        for j in range(3):
            buttons[i][j]["state"] = "disabled"

def reset():
    for i in range(3):
        for j in range(3):
            buttons[i][j]["text"] = ""
            buttons[i][j]["state"] = "normal"

root = tk.Tk()
root.title("Tic Tac Toe - Unbeatable AI")

buttons = [[None for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(root, text="", font=("Arial", 20), width=5, height=2,
                                  command=lambda r=i, c=j: clicked(r, c))
        buttons[i][j].grid(row=i, column=j)

reset_btn = tk.Button(root, text="Reset", font=("Arial", 14), command=reset)
reset_btn.grid(row=3, column=0, columnspan=3, sticky="nsew")

root.mainloop()
