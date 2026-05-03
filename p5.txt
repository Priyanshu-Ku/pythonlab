import os
import random

turn = 'X'
win = False
spaces = 9


def clear_console():
    if os.name == 'nt':
      os.system('cls')
    else:
      os.system('clear')


def draw(board):
  print("\n")
  for i in range(0, 7, 3):
    print(' ' + board[i] + ' | ' + board[i+1] + ' | ' + board[i+2])
    if i < 6:
      print('---|---|---')
  print("\n")


def player_input(board, spaces):
  pos = -1
  print("Player X's turn:")
  while pos == -1:
    try:
      print("Pick position 1-9:")
      pos = int(input())
      if pos < 1 or pos > 9 or board[pos - 1] != ' ':
        print("Invalid position. Try again.")
        pos = -1
    except:
      print("Enter a valid number.")
  board[pos - 1] = 'X'
  spaces -= 1
  return board, spaces


def machine_move(board, spaces):
  print("Machine O's turn...")
  available_positions = [i for i in range(9) if board[i] == ' ']
  pos = random.choice(available_positions)
  board[pos] = 'O'
  spaces -= 1
  return board, spaces


def check_win(board):
 # Rows
 for i in range(0, 7, 3):
   if board[i] == board[i+1] == board[i+2] != ' ':
    return board[i]
 # Columns
 for i in range(3):
    if board[i] == board[i+3] == board[i+6] != ' ':
        return board[i]
 # Diagonals
 if board[0] == board[4] == board[8] != ' ':
    return board[0]
 if board[2] == board[4] == board[6] != ' ':
    return board[2]
 
 return None


board = [' '] * 9
while not win and spaces:
  clear_console()
  draw(board)
  if turn == 'X':
    board, spaces = player_input(board, spaces)
    turn = 'O'
  else:
    board, spaces = machine_move(board, spaces)
    turn = 'X'
  win = check_win(board)

clear_console()
draw(board)
if win:
  print(f"{win} wins!")
else:
  print("It's a draw!")
