import tkinter as tk

# Tic Tac Toe: Human vs Human OR Human vs AI (Minimax)
AI_PLAYER = 'x'
HUMAN_PLAYER = 'o'
EMPTY = '_'

board = [[EMPTY for _ in range(3)] for _ in range(3)]
buttons = []
current_player = 'x'
active_mode = None
game_over = False
ai_turn = False


# -------------------- AI: Minimax (DFS) --------------------
def isMovesLeft(state):
    for row in range(3):
        for col in range(3):
            if state[row][col] == EMPTY:
                return True
    return False


def evaluate(state):
    # Check rows
    for row in range(3):
        if state[row][0] == state[row][1] == state[row][2]:
            if state[row][0] == AI_PLAYER:
                return 10
            if state[row][0] == HUMAN_PLAYER:
                return -10

    # Check columns
    for col in range(3):
        if state[0][col] == state[1][col] == state[2][col]:
            if state[0][col] == AI_PLAYER:
                return 10
            if state[0][col] == HUMAN_PLAYER:
                return -10

    # Check diagonals
    if state[0][0] == state[1][1] == state[2][2]:
        if state[0][0] == AI_PLAYER:
            return 10
        if state[0][0] == HUMAN_PLAYER:
            return -10

    if state[0][2] == state[1][1] == state[2][0]:
        if state[0][2] == AI_PLAYER:
            return 10
        if state[0][2] == HUMAN_PLAYER:
            return -10

    return 0


def minimax(state, depth, is_max):
    score = evaluate(state)
    if score == 10:
        return score - depth
    if score == -10:
        return score + depth
    if not isMovesLeft(state):
        return 0

    if is_max:
        best = -1000
        for row in range(3):
            for col in range(3):
                if state[row][col] == EMPTY:
                    state[row][col] = AI_PLAYER
                    best = max(best, minimax(state, depth + 1, False))
                    state[row][col] = EMPTY
        return best

    best = 1000
    for row in range(3):
        for col in range(3):
            if state[row][col] == EMPTY:
                state[row][col] = HUMAN_PLAYER
                best = min(best, minimax(state, depth + 1, True))
                state[row][col] = EMPTY
    return best


def findBestMove(state):
    best_value = -1000
    best_move = (-1, -1)
    for row in range(3):
        for col in range(3):
            if state[row][col] == EMPTY:
                state[row][col] = AI_PLAYER
                move_value = minimax(state, 0, False)
                state[row][col] = EMPTY
                if move_value > best_value:
                    best_value = move_value
                    best_move = (row, col)
    return best_move


# -------------------- Window and original interface --------------------
window = tk.Tk()
window.title('Tic Tac Toe')
window.geometry('500x500')
window.configure(bg='#20232a')

# Same title style as the original Human vs Human game
title = tk.Label(
    window,
    text='TIC TAC TOE',
    font=('Arial', 28, 'bold'),
    bg='#20232a',
    fg='white'
)
title.pack(pady=30)

status = tk.Label(
    window,
    text='Choose Game Mode',
    font=('Arial', 18),
    bg='#20232a',
    fg='white'
)

mode_frame = tk.Frame(window, bg='#20232a')
mode_frame.pack(pady=15)

board_frame = tk.Frame(window, bg='#20232a')

controls_frame = tk.Frame(window, bg='#20232a')


def refresh_board():
    for row in range(3):
        for col in range(3):
            value = board[row][col]
            state = 'normal'
            if value != EMPTY or game_over or ai_turn:
                state = 'disabled'
            buttons[row][col].config(
                text='' if value == EMPTY else value.upper(),
                state=state
            )


def finish_game(message):
    global game_over, ai_turn
    game_over = True
    ai_turn = False
    status.config(text=message)
    refresh_board()


def check_after_move(mark):
    score = evaluate(board)
    if score == 10:
        finish_game('Player X Wins!')
        return True
    if score == -10:
        finish_game('Player O Wins!')
        return True
    if not isMovesLeft(board):
        finish_game("It's a Draw!")
        return True
    return False


def ai_move():
    global ai_turn
    # If the user restarted or changed mode before this callback runs, do nothing.
    if game_over or not ai_turn or active_mode != 'ai':
        return

    move = findBestMove(board)
    if move == (-1, -1):
        finish_game("It's a Draw!")
        return

    row, col = move
    board[row][col] = AI_PLAYER
    ai_turn = False
    refresh_board()

    if not check_after_move(AI_PLAYER):
        status.config(text="Your Turn (O)")


def cell_clicked(row, col):
    global current_player, ai_turn

    if game_over or ai_turn or board[row][col] != EMPTY:
        return

    if active_mode == 'human':
        board[row][col] = current_player
        refresh_board()
        if check_after_move(current_player):
            return
        current_player = 'o' if current_player == 'x' else 'x'
        status.config(text=f"Player {current_player.upper()}'s Turn")
        return

    # Human vs AI: the human is O and the AI is X.
    board[row][col] = HUMAN_PLAYER
    refresh_board()
    if check_after_move(HUMAN_PLAYER):
        return

    ai_turn = True
    status.config(text='AI is thinking...')
    refresh_board()
    window.after(400, ai_move)


def start_game(mode):
    global active_mode, current_player, game_over, ai_turn
    active_mode = mode
    current_player = 'x'
    game_over = False
    ai_turn = False
    for row in range(3):
        for col in range(3):
            board[row][col] = EMPTY

    mode_frame.pack_forget()
    status.pack(pady=10)
    board_frame.pack()
    controls_frame.pack(pady=15)
    refresh_board()

    if mode == 'human':
        window.title('Tic Tac Toe - Human vs Human')
        status.config(text="Player X's Turn")
    else:
        window.title('Tic Tac Toe - Human vs AI')
        status.config(text='Your Turn (O)')


def back_to_modes():
    global active_mode, game_over, ai_turn
    active_mode = None
    game_over = True
    ai_turn = False
    board_frame.pack_forget()
    controls_frame.pack_forget()
    status.pack_forget()
    mode_frame.pack(pady=15)
    window.title('Tic Tac Toe')


def play_again():
    global current_player, game_over, ai_turn
    current_player = 'x'
    game_over = False
    ai_turn = False
    for row in range(3):
        for col in range(3):
            board[row][col] = EMPTY
    if active_mode == 'human':
        status.config(text="Player X's Turn")
    else:
        status.config(text='Your Turn (O)')
    refresh_board()


# Mode selection buttons
human_button = tk.Button(
    mode_frame,
    text='Human vs Human',
    font=('Arial', 16, 'bold'),
    width=18,
    bg='#eeeeee',
    command=lambda: start_game('human')
)
human_button.pack(pady=10)

ai_button = tk.Button(
    mode_frame,
    text='Human vs AI',
    font=('Arial', 16, 'bold'),
    width=18,
    bg='#eeeeee',
    command=lambda: start_game('ai')
)
ai_button.pack(pady=10)

# Same 3x3 buttons as the original interface
for row in range(3):
    row_buttons = []
    for col in range(3):
        button = tk.Button(
            board_frame,
            text='',
            font=('Arial', 30, 'bold'),
            width=5,
            height=2,
            bg='#eeeeee',
            command=lambda r=row, c=col: cell_clicked(r, c)
        )
        button.grid(row=row, column=col, padx=5, pady=5)
        row_buttons.append(button)
    buttons.append(row_buttons)

# Same Play Again button, plus a button to return to mode selection.
restart_button = tk.Button(
    controls_frame,
    text='Play Again',
    font=('Arial', 16, 'bold'),
    bg='#4CAF50',
    fg='white',
    command=play_again
)
restart_button.pack(side='left', padx=8)

change_mode_button = tk.Button(
    controls_frame,
    text='Change Mode',
    font=('Arial', 12, 'bold'),
    bg='#eeeeee',
    fg='black',
    command=back_to_modes
)
change_mode_button.pack(side='left', padx=8)

window.mainloop()
