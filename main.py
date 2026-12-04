
import tkinter as tk
from tkinter import messagebox

# Window setup
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("420x580")
root.configure(bg="#111827")
root.resizable(False, False)

# Game variables
board = [""] * 9
current_player = "X"
scores = {"X": 0, "O": 0, "Draw": 0}
game_over = False

BG = "#111827"
CARD = "#1F2937"
X_COLOR = "#38BDF8"
O_COLOR = "#C084FC"
WHITE = "#F9FAFB"
GREEN = "#34D399"

# Title
tk.Label(
    root, text="TIC TAC TOE",
    font=("Arial", 25, "bold"),
    bg=BG, fg=WHITE
).pack(pady=(25, 5))

tk.Label(
    root, text="CLASSIC TWO PLAYER GAME",
    font=("Arial", 9),
    bg=BG, fg="#9CA3AF"
).pack()

# Scoreboard
score_frame = tk.Frame(root, bg=CARD)
score_frame.pack(pady=20, padx=30, fill="x")

x_score = tk.Label(score_frame, text="X  0",
                   font=("Arial", 17, "bold"),
                   bg=CARD, fg=X_COLOR)
x_score.pack(side="left", expand=True, pady=15)

o_score = tk.Label(score_frame, text="O  0",
                   font=("Arial", 17, "bold"),
                   bg=CARD, fg=O_COLOR)
o_score.pack(side="right", expand=True, pady=15)

status = tk.Label(
    root, text="Player X's Turn",
    font=("Arial", 14, "bold"),
    bg=BG, fg=WHITE
)
status.pack(pady=10)

# Game board
game_frame = tk.Frame(root, bg=BG)
game_frame.pack(pady=10)

buttons = []

def check_winner():
    combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for combo in combinations:
        a, b, c = combo
        if board[a] and board[a] == board[b] == board[c]:
            return combo

    return None

def update_score():
    x_score.config(text=f"X  {scores['X']}")
    o_score.config(text=f"O  {scores['O']}")

def make_move(index):
    global current_player, game_over

    if board[index] or game_over:
        return

    board[index] = current_player

    color = X_COLOR if current_player == "X" else O_COLOR
    buttons[index].config(
        text=current_player,
        fg=color,
        state="disabled"
    )

    winner_combo = check_winner()

    if winner_combo:
        game_over = True
        scores[current_player] += 1

        for i in winner_combo:
            buttons[i].config(bg="#166534")

        status.config(
            text=f"Player {current_player} Wins!",
            fg=GREEN
        )

        update_score()
        return

    if all(board):
        game_over = True
        scores["Draw"] += 1
        status.config(text="It's a Draw!", fg="#FBBF24")
        return

    current_player = "O" if current_player == "X" else "X"

    status.config(
        text=f"Player {current_player}'s Turn",
        fg=X_COLOR if current_player == "X" else O_COLOR
    )

# Create 9 buttons
for i in range(9):
    button = tk.Button(
        game_frame,
        text="",
        font=("Arial", 26, "bold"),
        width=5,
        height=1,
        bg=CARD,
        fg=WHITE,
        activebackground="#374151",
        relief="flat",
        bd=0,
        command=lambda i=i: make_move(i)
    )

    button.grid(row=i // 3, column=i % 3, padx=5, pady=5)
    buttons.append(button)

def restart_game():
    global board, current_player, game_over

    board = [""] * 9
    current_player = "X"
    game_over = False

    for button in buttons:
        button.config(
            text="",
            bg=CARD,
            fg=WHITE,
            state="normal"
        )

    status.config(text="Player X's Turn", fg=WHITE)

def reset_scores():
    global scores
    scores = {"X": 0, "O": 0, "Draw": 0}
    update_score()
    restart_game()

# Controls
tk.Button(
    root,
    text="↻  New Game",
    font=("Arial", 12, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    relief="flat",
    cursor="hand2",
    command=restart_game
).pack(fill="x", padx=45, pady=(20, 8), ipady=10)

tk.Button(
    root,
    text="Reset Scores",
    font=("Arial", 10),
    bg=BG,
    fg="#9CA3AF",
    activebackground=BG,
    relief="flat",
    cursor="hand2",
    command=reset_scores
).pack(pady=5)

tk.Label(
    root,
    text="Built with Python & Tkinter",
    font=("Arial", 9),
    bg=BG,
    fg="#6B7280"
).pack(side="bottom", pady=12)

root.mainloop()
