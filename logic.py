from gui import *
from PyQt6.QtWidgets import *
import random

class Logic(QMainWindow, Ui_MainWindow):
    """
    Class connecting the gui inputs to logic and changing displays
    """
    def __init__(self) -> None:
        """
        Method to set up the start by
        creating the two boards of data,
        tracking ship health data,
        and connecting inputs to functions
        """
        super().__init__()
        self.setupUi(self)

        self.game_in_progress: bool = False
        self.username: str = ""

        self.player_ships: list = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
        self.player_pt_health: int = 2
        self.player_destroyer_health: int = 3
        self.player_submarine_health: int = 3
        self.player_battleship_health: int = 4
        self.player_carrier_health: int = 5
        self.player_boats_hit: int = 0

        self.player_guess_board: list = [[self.player_A1, self.player_A2, self.player_A3, self.player_A4, self.player_A5, self.player_A6, self.player_A7, self.player_A8, self.player_A9, self.player_A10],
                                   [self.player_B1, self.player_B2, self.player_B3, self.player_B4, self.player_B5, self.player_B6, self.player_B7, self.player_B8, self.player_B9, self.player_B10],
                                   [self.player_C1, self.player_C2, self.player_C3, self.player_C4, self.player_C5, self.player_C6, self.player_C7, self.player_C8, self.player_C9, self.player_C10],
                                   [self.player_D1, self.player_D2, self.player_D3, self.player_D4, self.player_D5, self.player_D6, self.player_D7, self.player_D8, self.player_D9, self.player_D10],
                                   [self.player_E1, self.player_E2, self.player_E3, self.player_E4, self.player_E5, self.player_E6, self.player_E7, self.player_E8, self.player_E9, self.player_E10],
                                   [self.player_F1, self.player_F2, self.player_F3, self.player_F4, self.player_F5, self.player_F6, self.player_F7, self.player_F8, self.player_F9, self.player_F10],
                                   [self.player_G1, self.player_G2, self.player_G3, self.player_G4, self.player_G5, self.player_G6, self.player_G7, self.player_G8, self.player_G9, self.player_G10],
                                   [self.player_H1, self.player_H2, self.player_H3, self.player_H4, self.player_H5, self.player_H6, self.player_H7, self.player_H8, self.player_H9, self.player_H10],
                                   [self.player_I1, self.player_I2, self.player_I3, self.player_I4, self.player_I5, self.player_I6, self.player_I7, self.player_I8, self.player_I9, self.player_I10],
                                   [self.player_J1, self.player_J2, self.player_J3, self.player_J4, self.player_J5, self.player_J6, self.player_J7, self.player_J8, self.player_J9, self.player_J10]]

        self.bot_ships: list = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
        self.bot_pt_health: int = 2
        self.bot_destroyer_health: int = 3
        self.bot_submarine_health: int = 3
        self.bot_battleship_health: int = 4
        self.bot_carrier_health: int = 5
        self.bot_boats_hit: int = 0

        self.player_display_board: list = [[self.player_A1_2, self.player_A2_2, self.player_A3_2, self.player_A4_2, self.player_A5_2, self.player_A6_2, self.player_A7_2, self.player_A8_2, self.player_A9_2, self.player_A10_2],
                                    [self.player_B1_2, self.player_B2_2, self.player_B3_2, self.player_B4_2, self.player_B5_2, self.player_B6_2, self.player_B7_2, self.player_B8_2, self.player_B9_2, self.player_B10_2],
                                    [self.player_C1_2, self.player_C2_2, self.player_C3_2, self.player_C4_2, self.player_C5_2, self.player_C6_2, self.player_C7_2, self.player_C8_2, self.player_C9_2, self.player_C10_2],
                                    [self.player_D1_2, self.player_D2_2, self.player_D3_2, self.player_D4_2, self.player_D5_2, self.player_D6_2, self.player_D7_2, self.player_D8_2, self.player_D9_2, self.player_D10_2],
                                    [self.player_E1_2, self.player_E2_2, self.player_E3_2, self.player_E4_2, self.player_E5_2, self.player_E6_2, self.player_E7_2, self.player_E8_2, self.player_E9_2, self.player_E10_2],
                                    [self.player_F1_2, self.player_F2_2, self.player_F3_2, self.player_F4_2, self.player_F5_2, self.player_F6_2, self.player_F7_2, self.player_F8_2, self.player_F9_2, self.player_F10_2],
                                    [self.player_G1_2, self.player_G2_2, self.player_G3_2, self.player_G4_2, self.player_G5_2, self.player_G6_2, self.player_G7_2, self.player_G8_2, self.player_G9_2, self.player_G10_2],
                                    [self.player_H1_2, self.player_H2_2, self.player_H3_2, self.player_H4_2, self.player_H5_2, self.player_H6_2, self.player_H7_2, self.player_H8_2, self.player_H9_2, self.player_H10_2],
                                    [self.player_I1_2, self.player_I2_2, self.player_I3_2, self.player_I4_2, self.player_I5_2, self.player_I6_2, self.player_I7_2, self.player_I8_2, self.player_I9_2, self.player_I10_2],
                                    [self.player_J1_2, self.player_J2_2, self.player_J3_2, self.player_J4_2, self.player_J5_2, self.player_J6_2, self.player_J7_2, self.player_J8_2, self.player_J9_2, self.player_J10_2]]

        self.new_game.clicked.connect(lambda: self.game_start())
        self.submit.clicked.connect(lambda: self.submit_guess())



    def randomize_ships(self, board: list) -> None:
        """
        Method to randomize the ships when a game starts
        first randomizes whether to be vertical or horizontal,
        then searches for valid spots based on ship length,
        then places ships based on the valid openings
        :param board: the player or bot ships
        """
        num_ships_placed = 0
        while num_ships_placed <= 4:
            vert = random.randint(0, 1)
            if vert == 0:
                is_vertical = True
            else:
                is_vertical = False
            if num_ships_placed == 0:
                ship_length = 5
            elif num_ships_placed == 1:
                ship_length = 4
            elif num_ships_placed == 2:
                ship_length = 3
            elif num_ships_placed == 3:
                ship_length = 3
            else:
                ship_length = 2

            can_place = []
            if is_vertical:
                for r in range(len(board) - ship_length + 1):
                    for c in range(len(board[r])):
                        placeable = True
                        x = 0
                        while x < ship_length:
                            if board[r+x][c] != 0:
                                placeable = False
                            x += 1
                        if placeable:
                            can_place.append([r,c])
            else:
                for r in range(len(board)):
                    for c in range(len(board[r]) - ship_length + 1):
                        placeable = True
                        x = 0
                        while x < ship_length:
                            if board[r][c+x] != 0:
                                placeable = False
                            x += 1
                        if placeable:
                            can_place.append([r,c])

            position = random.randint(0, len(can_place)-1)
            if is_vertical:
                if num_ships_placed == 0:
                    board[can_place[position][0]][can_place[position][1]] = 1
                    board[can_place[position][0] + 1][can_place[position][1]] = 1
                    board[can_place[position][0] + 2][can_place[position][1]] = 1
                    board[can_place[position][0] + 3][can_place[position][1]] = 1
                    board[can_place[position][0] + 4][can_place[position][1]] = 1
                elif num_ships_placed == 1:
                    board[can_place[position][0]][can_place[position][1]] = 2
                    board[can_place[position][0] + 1][can_place[position][1]] = 2
                    board[can_place[position][0] + 2][can_place[position][1]] = 2
                    board[can_place[position][0] + 3][can_place[position][1]] = 2
                elif num_ships_placed == 2:
                    board[can_place[position][0]][can_place[position][1]] = 3
                    board[can_place[position][0] + 1][can_place[position][1]] = 3
                    board[can_place[position][0] + 2][can_place[position][1]] = 3
                elif num_ships_placed == 3:
                    board[can_place[position][0]][can_place[position][1]] = 4
                    board[can_place[position][0] + 1][can_place[position][1]] = 4
                    board[can_place[position][0] + 2][can_place[position][1]] = 4
                elif num_ships_placed == 4:
                    board[can_place[position][0]][can_place[position][1]] = 5
                    board[can_place[position][0] + 1][can_place[position][1]] = 5
            else:
                if num_ships_placed == 0:
                    board[can_place[position][0]][can_place[position][1]] = 1
                    board[can_place[position][0]][can_place[position][1] + 1] = 1
                    board[can_place[position][0]][can_place[position][1] + 2] = 1
                    board[can_place[position][0]][can_place[position][1] + 3] = 1
                    board[can_place[position][0]][can_place[position][1] + 4] = 1
                elif num_ships_placed == 1:
                    board[can_place[position][0]][can_place[position][1]] = 2
                    board[can_place[position][0]][can_place[position][1] + 1] = 2
                    board[can_place[position][0]][can_place[position][1] + 2] = 2
                    board[can_place[position][0]][can_place[position][1] + 3] = 2
                elif num_ships_placed == 2:
                    board[can_place[position][0]][can_place[position][1]] = 3
                    board[can_place[position][0]][can_place[position][1] + 1] = 3
                    board[can_place[position][0]][can_place[position][1] + 2] = 3
                elif num_ships_placed == 3:
                    board[can_place[position][0]][can_place[position][1]] = 4
                    board[can_place[position][0]][can_place[position][1] + 1] = 4
                    board[can_place[position][0]][can_place[position][1] + 2] = 4
                elif num_ships_placed == 4:
                    board[can_place[position][0]][can_place[position][1]] = 5
                    board[can_place[position][0]][can_place[position][1] + 1] = 5

            num_ships_placed += 1



    def game_start(self) -> None:
        """
        Method called when a new game starts
        begins by checking for a valid username,
        then resets the clickability of the player guess board,
        then resets all the variables to their original values,
        then calls the randomize ships function for both the player and bot
        then displays where the user ships are that the bot would be guessing
        """
        self.username = self.username_input.text().strip()
        if self.username == "":
            self.player_feedback.setText("Please enter a username")
            self.bot_feedback.setText("to start the game")
        else:
            self.game_in_progress = True
            self.player_label.setText(f"{self.username} Guesses")
            self.player_label_2.setText(f"{self.username} Ships")
            self.username_input.setText("")
            self.username_input.deselect()

            for row in range(len(self.player_guess_board)):
                for col in range(len(self.player_guess_board[row])):
                    self.player_guess_board[row][col].setCheckable(True)
                    self.player_guess_board[row][col].setChecked(False)
                    self.player_guess_board[row][col].setStyleSheet("background-color: rgb(0, 0, 0);")

            self.player_feedback.setText("Game started!")
            self.bot_feedback.setText("Awaiting first move!")

            self.player_ships = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
            self.player_pt_health = 2
            self.player_destroyer_health = 3
            self.player_submarine_health = 3
            self.player_battleship_health = 4
            self.player_carrier_health = 5
            self.player_boats_hit = 0

            self.bot_ships = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
            self.bot_pt_health = 2
            self.bot_destroyer_health = 3
            self.bot_submarine_health = 3
            self.bot_battleship_health = 4
            self.bot_carrier_health = 5
            self.bot_boats_hit = 0

            self.randomize_ships(self.player_ships)
            self.randomize_ships(self.bot_ships)

            for row in range(len(self.player_ships)):
                for col in range(len(self.player_ships[row])):
                    if self.player_ships[row][col] == 0:
                        self.player_display_board[row][col].setStyleSheet("background: rgb(200, 200, 255);")
                    else:
                        self.player_display_board[row][col].setStyleSheet("background: rgb(255, 200, 200);")



    def guess(self, ships: list, row: int, col: int) -> str:
        """
        Method to check what happens with each guess by checking the position value
        :param ships: either the player or bot ship lists
        :param row: the row of the guess
        :param col: the column of the guess
        :return: string value that would be set to the feedback
        """
        if ships[row][col] == 0:
            ships[row][col] = 6
            if ships == self.player_ships:
                self.player_display_board[row][col].setStyleSheet("background: rgb(100, 100, 255);")
            else:
                self.player_guess_board[row][col].setStyleSheet("background: rgb(100, 100, 255);")
            return f"Miss at position {row+1}-{col+1}"
        elif ships[row][col] == 1:
            ships[row][col] = 7
            if ships == self.player_ships:
                self.player_display_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.bot_boats_hit += 1
                self.player_carrier_health -= 1
                if self.player_carrier_health == 0:
                    return "Hit! Carrier sunk!"
                else:
                    return f"Hit at position {row+1}-{col+1}"
            else:
                self.player_guess_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.player_boats_hit += 1
                self.bot_carrier_health -= 1
                if self.bot_carrier_health == 0:
                    return "Hit! Carrier sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
        elif ships[row][col] == 2:
            ships[row][col] = 8
            if ships == self.player_ships:
                self.player_display_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.bot_boats_hit += 1
                self.player_battleship_health -= 1
                if self.player_battleship_health == 0:
                    return "Hit! Battleship sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
            else:
                self.player_guess_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.player_boats_hit += 1
                self.bot_battleship_health -= 1
                if self.bot_battleship_health == 0:
                    return "Hit! Battleship sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
        elif ships[row][col] == 3:
            ships[row][col] = 9
            if ships == self.player_ships:
                self.player_display_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.bot_boats_hit += 1
                self.player_submarine_health -= 1
                if self.player_submarine_health == 0:
                    return "Hit! Submarine sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
            else:
                self.player_guess_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.player_boats_hit += 1
                self.bot_submarine_health -= 1
                if self.bot_submarine_health == 0:
                    return "Hit! Submarine sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
        elif ships[row][col] == 4:
            ships[row][col] = 10
            if ships == self.player_ships:
                self.player_display_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.bot_boats_hit += 1
                self.player_destroyer_health -= 1
                if self.player_destroyer_health == 0:
                    return "Hit! Destroyer sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
            else:
                self.player_guess_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.player_boats_hit += 1
                self.bot_destroyer_health -= 1
                if self.bot_destroyer_health == 0:
                    return "Hit! Destroyer sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
        else:
            ships[row][col] = 11
            if ships == self.player_ships:
                self.player_display_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.bot_boats_hit += 1
                self.player_pt_health -= 1
                if self.player_pt_health == 0:
                    return "Hit! Patrol boat sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"
            else:
                self.player_guess_board[row][col].setStyleSheet("background: rgb(255, 100, 100);")
                self.player_boats_hit += 1
                self.bot_pt_health -= 1
                if self.bot_pt_health == 0:
                    return "Hit! Patrol boat sunk!"
                else:
                    return f"Hit at position {row + 1}-{col + 1}"


    def submit_guess(self) -> None:
        """
        Method to process if the player actually guessed and give feedback if the game ends
        first checks to see if the game has started to prompt the user towards the username and start
        then checks to see if the user guessed
        then checks to see if the player won and ends the game if they did
        if they did not, has the bot guess randomly in a spot not guessed yet
        then checks to see if the bot won and ends the game if they did
        """
        if self.game_in_progress:
            did_guess = False
            for row in range(len(self.player_guess_board)):
                for col in range(len(self.player_guess_board[row])):
                    if self.player_guess_board[row][col].isChecked():
                        self.player_feedback.setText(self.guess(self.bot_ships, row, col))
                        self.player_guess_board[row][col].setChecked(False)
                        self.player_guess_board[row][col].setCheckable(False)
                        did_guess = True

            if did_guess:
                if self.player_boats_hit == 17:
                    self.game_in_progress = False
                    self.player_feedback.setText(f"{self.username} wins!")
                    self.bot_feedback.setText("Press reset to play again!")
                    for row in range(len(self.player_guess_board)):
                        for col in range(len(self.player_guess_board[row])):
                            self.player_guess_board[row][col].setCheckable(False)
                else:
                    random_x = random.randint(0, len(self.player_ships) - 1)
                    random_y = random.randint(0, len(self.player_ships[random_x]) - 1)
                    while self.player_ships[random_x][random_y] != 0:
                        random_x = random.randint(0, len(self.player_ships) - 1)
                        random_y = random.randint(0, len(self.player_ships[random_x]) - 1)
                    self.bot_feedback.setText(self.guess(self.player_ships, random_x, random_y))
                    if self.bot_boats_hit == 17:
                        self.game_in_progress = False
                        self.player_feedback.setText(f"{self.username} lost!")
                        self.bot_feedback.setText("Press reset to play again!")
                        for row in range(len(self.player_guess_board)):
                            for col in range(len(self.player_guess_board[row])):
                                self.player_guess_board[row][col].setCheckable(False)
            else:
                self.player_feedback.setText("Must select a coordinate")
        else:
            self.player_feedback.setText("No game in progress")
            self.bot_feedback.setText("Insert username and start")