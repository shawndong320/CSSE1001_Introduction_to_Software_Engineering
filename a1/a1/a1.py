from typing import Optional
from support import *

def num_hours() -> float:
      return 35.0

def create_empty_board(board_size: int) -> list[str]:
      """
      Generates a new empty board of the specified size.

      Parameters:
            board_size (int): The size of the board (both rows and columns).
            rows (int): Number of rows. 
            cols (int): Number of columns.
            empty_board (list): The list of the empty board.

      Returns:
            list[str]: A list of strings which represent an empty board.
            Each string in the list represents a row on the board.
      """
      rows = cols = board_size
      empty_board = []
      
      for _ in range(rows):
            empty_board.append(EMPTY_SQUARE * cols)

      return empty_board

def get_square(board: list[str], position: tuple[int,int]) -> str:
      """
      Retrieves the character of a specific square on the board.

      Parameters:
            board (list[str]): The game board represented as a list of strings.
            position (tuple[int, int]): A tuple representing the 
            (row, column) position on the board.
            square_string (str): The character present at the given 
            (row, column) position within the given board.
      
      Returns:
            str: The content of the specified square on the board.
      """
      square_string = board[position[0]][position[1]]
      return square_string

def change_square(board: list[str], position: tuple[int, int],
                  new_square: str) -> None:
      """
      Replaces the character at the given (row, column) position with new 
      square.
    
      Parameters:
            board (list[str]): The game board represented as a list of strings.
            position (tuple[int, int]): A tuple representing the 
            (row, column) position on the board.
            new_square (str): The new value to set at the specified square.

      Returns:
            None
      """
      rows, cols = position
      row_list = list(board[rows])
      row_list[cols] = new_square
      board[rows] = ''.join(row_list) 

def coordinate_to_position(coordinate: str) -> tuple[int, int]:
      """
      Converts a board coordinate (e.g., 'A1', 'B2') into a tuple representing
      the corresponding row and column indices.
    
      Parameters:
            coordinate (str): The board coordinate in the format of a letter 
            (column) followed by a number (row), e.g., 'A1', 'C3'.
    
      Returns:
            tuple[int, int]: A tuple where the first element is the row index
            and the second element is the column index.

      """
      col_dict = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6,
            'H': 7, 'I': 8}
      col = col_dict.get(coordinate[0])
      row = int(coordinate[1]) - 1

      return (row, col)

def can_place_ship(board: list[str], ship: list[tuple[int,int]]) -> bool:
      """
      Checks if a ship can be placed on the board at the specified positions.

      Parameters:
            board (list[str]): The game board represented as a list of strings.
            ship (list[tuple[int, int]]): A list of tuples where each tuple 
            represents a (row, column) position on the board where part of the
            ship would be placed.
      
      Returns:
            bool: True if the ship can be placed on the board without 
            overlapping with other ships or obstacles, False otherwise.            
      """
      for ship_position in ship:
            row = ship_position[0]
            col = ship_position[1]
            if board[int(row)][int(col)] != EMPTY_SQUARE:
                  return False
            
            return True

def place_ship(board: list[str], ship: list[tuple[int,int]]) -> None:
      """
      Places a ship on the board by marking the specified positions with the 
      active ship symbol.

      Parameters:
            board (list[str]): The game board represented as a list of strings.
            ship (list[tuple[int, int]]): A list of tuples where each tuple
            represents a (row, column) position on the board where part of the
            ship will be placed.
      """
      for ship_position in ship:
            row = ship_position[0]
            col = ship_position[1]
            row_list = list(board[int(row)])
            row_list[int(col)] = ACTIVE_SHIP_SQUARE
            board[int(row)] = ''.join(row_list)

def attack(board: list[str], position: tuple[int, int]) -> None:
      """
      Executes an attack on the board at the specified position, updating the 
      board to reflect whether a ship was hit or if the attack was a miss.
    
      Parameters:
            board (list[str]): The game board represented as a list of strings.
            position (tuple[int, int]): A tuple representing the (row, column)
            position on the board to attack.
    
      Returns:
            None
      """
      row, col = position[0], position[1]
      row_list = list(board[row])

      if row_list[col] == ACTIVE_SHIP_SQUARE:
            row_list[col] = DEAD_SHIP_SQUARE
      elif row_list[col] == EMPTY_SQUARE:
            row_list[col] = MISS_SQUARE

      board[row] = ''.join(row_list)

def display_board(board: list[str], show_ships: bool) -> None:
      """
      Displays the game board. Optionally hides ships depending on the 
      show_ships flag.
    
      Parameters:
            board (list[str]): The game board represented as a list of strings.
            show_ships (bool): If True, the ships are displayed. If False, 
            ships are hidden.
    
      Returns:
            None
      """
      letter = []

      for item in range(len(board)):
            letter.append(chr(65 + item))
            first_row = ''.join(letter)
      print(f' /{first_row}')
      
      for i in range(len(board)):
            if show_ships:
                  print(f'{i+1}{ROW_SEPARATOR}{board[i]}')
            else:
                  hidden_row = ''
                  for cell in board[i]:
                        if cell == 'O':
                              hidden_row += '~'
                        else:
                              hidden_row += str(cell)
                  
                  print(f'{i+1}{ROW_SEPARATOR}{hidden_row}')

def get_player_hp(board: list[str]) -> int:
      """
      Calculates the player's remaining hit points (HP) based on the number of 
      active ship squares on the board.
    
      Parameters:
            board (list[str]): The game board represented as a list of strings.
    
      Returns:
            int: The total number of ship squares ('O') remaining on the
            board, which corresponds to the player's HP.
      """
      result = 0

      for i in range(len(board)):
            row_list = board[i]
            for j in range(len(board)):
                  if row_list[j] == 'O':
                        result += 1

      return result
      
def display_game(p1_board: list[str], p2_board: list[str],
                 show_ships: bool) -> None:
      """
      Displays the current state of the game, including both players' boards 
      and their remaining hit points (HP).
    
      Parameters:
            p1_board (list[str]): The game board for Player 1.
            p2_board (list[str]): The game board for Player 2.
            show_ships (bool): If True, ships are displayed on the boards. 
            If False, ships are hidden.
    
      Returns:
      None
      """
      p1_hp = get_player_hp(p1_board)

      if p1_hp == 1:
            print("PLAYER 1: 1 life remaining")
      else:
            print(f'PLAYER 1: {p1_hp} lives remaining')

      display_board(p1_board, show_ships)

      p2_hp = get_player_hp(p2_board)

      if p2_hp == 1:
            print("PLAYER 2: 1 life remaining")
      else:
            print(f'PLAYER 2: {p2_hp} lives remaining')

      display_board(p2_board, show_ships)

def is_valid_coordinate(coordinate: str, board_size: int) -> tuple[bool, str]:
      """
      Validates a coordinate based on the board size. Ensures that the 
      coordinate is of the correct format and within the board boundaries.
      
      Parameters:
            coordinate (str): The coordinate to validate, in the format of a 
            letter followed by a number (e.g., 'A1').
            board_size (int): The size of the board, determining the valid 
            range of letters and numbers.
      
      Returns:
            tuple[bool, str]: A tuple where the first element is a boolean 
            indicating if the coordinate is valid, and the second element is
            an error message string (empty if valid).
      """
      if len(coordinate) != 2:
            return (False, INVALID_COORDINATE_LENGTH)
      
      row, col = coordinate[0], coordinate[1]
      
      if not row.isalpha() or row >= chr(65 + board_size):
            return (False, INVALID_COORDINATE_LETTER)
      
      if not col.isdigit() or col > str(board_size) or col == '0':
            return (False, INVALID_COORDINATE_NUMBER)
      
      if row < chr(65 + board_size) and int(col) <= board_size:
            return (True, '')

def is_valid_coordinate_sequence(coordinate_sequence: str,
                                 ship_length: int,
                                 board_size: int) -> tuple[bool, str]:
      """
      Validates a sequence of coordinates to ensure they are valid and match 
      the expected ship length.
      
      Parameters:
            coordinate_sequence (str): A string of coordinates separated by
            commas, representing the positions of a ship on the board.
            ship_length (int): The expected length of the ship, which should 
            match the number of coordinates in the sequence.
            board_size (int): The size of the board, determining the valid 
            range of coordinates.
      
      Returns:
            tuple[bool, str]: A tuple where the first element is a boolean 
            indicating if the coordinate sequence is valid, and the second 
            element is an error message string (empty if valid).
      """
      substrings = coordinate_sequence.split(',')
      count = len(substrings)
   
      if count != ship_length:
            return (False, INVALID_COORDINATE_SEQUENCE_LENGTH)
      
      for i in range(len(substrings)):
            cell = substrings[i]
            result = is_valid_coordinate(cell, board_size)
            if not result[0]:
                  return result
            
      return (True, '')

def build_ship(coordinate_sequence: str) -> list[tuple[int, int]]:
      """
      Converts a sequence of coordinates into a list of position tuples, 
      representing the positions of a ship on the board.
    
      Parameters:
            coordinate_sequence (str): A string of coordinates separated by 
            commas, representing the positions of a ship on the board.
    
      Returns:
            list[tuple[int, int]]: A list of tuples where each tuple represents
            a (row, column) position on the board.
    """
      substrings = coordinate_sequence.split(',')
      char_dict = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5,
                   'G': 6, 'H': 7, 'I': 8}
      char_list = []
      
      for i in range(len(substrings)):
            cell = substrings[i]
            col, row = cell[0], cell[1]
            position_tuple = (int(row) - 1, char_dict[col])
            char_list.append(position_tuple)

      return char_list

def setup_board(board_size: int, ship_sizes: list[int]) -> list[str]:
      """
      Sets up the game board by placing ships of various sizes based on user 
      input.
      
      Parameters:
            board_size (int): The size of the board (number of rows and 
            columns).
            ship_sizes (list[int]): A list of integers representing the sizes 
            of the ships to be placed.
      
      Returns:
            list[str]: The final game board with all ships placed.
      """
      board = create_empty_board(board_size)
      display_board(board, True)
      char_dict = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5,
                         'G': 6, 'H': 7, 'I': 8}
      
      for ship_size in ship_sizes:
            while True:
                  input_strings = input(f"Enter a comma separated list of"
                                          f" {ship_size} coordinates: ")
                  place_ship_list = input_strings.split(',')
                  place_ship_strings = ','.join(place_ship_list)
                  tuple_list = []
                  is_valid_bool, error_message = is_valid_coordinate_sequence(
                        place_ship_strings,
                        ship_size,
                        board_size)
                  
                  if not is_valid_bool:
                        print(error_message)
                        display_board(board, True)
                        continue
                        
                  for coordinate in place_ship_list:
                        letter = coordinate[0]
                        number = coordinate[1]
                        tuple_list.append((int(number) - 1, char_dict[letter]))
      
                  if not can_place_ship(board, tuple_list):
                        print("Ship placement would overlap another ship.")
                        display_board(board, True)
              
                  else:
                        place_ship(board, tuple_list)
                        if ship_size != ship_sizes[-1]:
                              display_board(board, True)
                              break
                        else:
                              break

      return board

def get_winner(p1_board: list[str], p2_board: list[str]) -> Optional[str]:
      """
      Determines the winner of the game based on the remaining hit points (HP)
      of both players' boards.
    
      Parameters:
            p1_board (list[str]): The game board for Player 1.
            p2_board (list[str]): The game board for Player 2.
    
      Returns:
            Optional[str]: The name of the winner ("PLAYER_ONE" or
            "PLAYER_TWO") if one player has no remaining HP, otherwise None
            if the game is still ongoing.
      """
      p1_hp, p2_hp = get_player_hp(p1_board), get_player_hp(p2_board)
      
      if p1_hp == 0:
            return PLAYER_TWO
      elif p2_hp == 0:
            return PLAYER_ONE

def make_attack(target_board: list[str]) -> None:
      """
      Prompts the player to input a coordinate and performs an attack on the
      target board at the specified location.
      
      Parameters:
            target_board (list[str]): The game board to attack, represented
            as a list of strings.
      
      Returns:
            None
      """
      board_size = len(str(target_board).split(','))
      col_dict = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6,
                 'H': 7, 'I': 8}
      
      while True:
            coordinate_attack = input("Enter a coordinate to attack: ")
            is_valid_bool, error_message = is_valid_coordinate(
                                                            coordinate_attack,
                                                            board_size)         
            if is_valid_bool:
                  break
            print(error_message)
            
      attack(target_board, (int(coordinate_attack[1]) - 1,
                            col_dict[coordinate_attack[0]]))

def play_game() -> None:
      """
      Runs the main game loop. Players set up their boards, take turns
      attacking each other's boards, and the game ends when a winner is
      determined.
    
      Parameters:
            None
    
      Returns:
            None
      """
      board_size = int(input("Enter board size: "))
      ship_sizes = input("Enter ships sizes: ")
      shipsizes_list_str = ship_sizes.split(",")
      shipsizes_list_int = []

      for ship_size_str in shipsizes_list_str:
            shipsizes_list_int.append(int(ship_size_str))

      print(DIVIDER_MESSAGE)

      print(P1_PLACEMENT_MESSAGE)
      p1_board_list = setup_board(board_size, shipsizes_list_int)
      
      print(P2_PLACEMENT_MESSAGE)
      p2_board_list = setup_board(board_size, shipsizes_list_int)
      
      i = 0
      while True:
            i += 1

            print(NEXT_TURN_GRAPHIC)

            display_game(p1_board_list, p2_board_list, False)

            if i % 2 == 1:
                  print(f"\n{PLAYER_ONE}'s turn!")
                  make_attack(p2_board_list)
            else:
                  print(f"\n{PLAYER_TWO}'s turn!")
                  make_attack(p1_board_list)

            result = get_winner(p1_board_list, p2_board_list)
            if result is None:
                  continue
            else:
                  print(GAME_OVER_GRAPHIC)
                  print(f"{result} won!")

                  p1_hp = get_player_hp(p1_board_list)
                  p2_hp = get_player_hp(p2_board_list)

                  if p1_hp == 1:
                        print(f"{PLAYER_ONE}: {p1_hp} life remaining")
                  else:
                        print(f"{PLAYER_ONE}: {p1_hp} lives remaining")
                  display_board(p1_board_list, True)

                  if p2_hp == 1:
                        print(f"{PLAYER_TWO}: {p2_hp} life remaining")
                  else:
                        print(f"{PLAYER_TWO}: {p2_hp} lives remaining")
                  display_board(p2_board_list, True)
                  break
      pass

if __name__ == "__main__":
    play_game()


