import random


class TicTacToe:
    def __init__(self):
        self.values = [' ', ' ', ' ',
                       ' ', ' ', ' ',
                       ' ', ' ', ' ']
    def print_map(self):
        print("* * * * * * *\n"
             f"* {self.values[0]} * {self.values[1]} * {self.values[2]} *\n"
              "* * * * * * *\n"
             f"* {self.values[3]} * {self.values[4]} * {self.values[5]} *\n"
              "* * * * * * *\n"
             f"* {self.values[6]} * {self.values[7]} * {self.values[8]} *\n"
              "* * * * * * *\n")

    def checker(self, mv):
        if mv < 1 or mv > 9:
            print("Error: Try again")
            return True
        if self.values[mv - 1] != ' ':
            print("Error: Try again")
            return True

    def check_win(self):
        patterns = [[0, 1, 2], [3, 4, 5], [6, 7, 8],
                    [0, 3, 6], [1, 4, 7], [2, 5, 8],
                    [0, 4, 8], [2, 4, 6]]
        o = 'O'
        x = 'X'
        for pattern in patterns:
            if self.values[pattern[0]] == x and self.values[pattern[1]] == x and self.values[pattern[2]] == x:
                return 1
            if self.values[pattern[0]] == o and self.values[pattern[1]] == o and self.values[pattern[2]] == o:
                return 2
        full = True
        for slot in self.values:
            if slot == ' ':
                full = False
                break
        if full:
            return 3
        return 0

    def find_missing(self, pattern):
        if self.values[pattern[0]] == ' ':
            return pattern[0]
        if self.values[pattern[1]] == ' ':
            return pattern[1]
        if self.values[pattern[2]] == ' ':
            return pattern[2]


    def bot_move(self, c):
        if self.values[4] == ' ':
            self.values[4] = c
            return 5
        if c == 'X':
            op = 'O'
        else:
            op = 'X'

        patterns = [[0, 1, 2], [3, 4, 5], [6, 7, 8],
                    [0, 3, 6], [1, 4, 7], [2, 5, 8],
                    [0, 4, 8], [2, 4, 6]]

        for pattern in patterns:
            enemy_win = 0
            bot_win = 0
            for index in pattern:
                if self.values[index] == op:
                    enemy_win += 1
                    bot_win -= 1
                if self.values[index] == c:
                    bot_win += 1
                    enemy_win -= 1
            if bot_win == 2:
                print("here bot")
                i = self.find_missing(pattern)
                self.values[i] = c
                return i
            if enemy_win == 2:
                print("here enemy")
                i = self.find_missing(pattern)
                self.values[i] = c
                return i

        corners = [0, 2, 6, 8]
        edges = [1, 3, 5, 7]
        random.shuffle(corners)
        random.shuffle(edges)

        for corner in corners:
            if self.values[corner] == ' ':
                self.values[corner] = c
                return corner
        for edge in edges:
            if self.values[edge] == ' ':
                self.values[edge] = c
                return corner


    def play(self, players):
        global player1, player2
        moves = 0
        if players == 0:
            player1 = "bot"
            player2 = "bot"
        if players == 1:
            player1 = "player1"
            player2 = "bot"
        if players == 2:
            player1 = "player1"
            player2 = "player2"

        while True:
            self.print_map()
            check = self.check_win()
            if check == 1:
                print("X: Player 1 wins the game!")
                return 0
            elif check == 2:
                print("O: Player 2 wins the game!")
                return 1
            elif check == 3:
                print("XO: It's a draw!")
                return 2
            print("Moves: ", moves)
            if moves % 2 == 0:
                if player1 == "player1":
                    mv1 = int(input("X: Player 1 move: "))
                    if self.checker(mv1):
                        continue
                    self.values[mv1 - 1] = 'X'
                else:
                    print("X: Bot move: ", self.bot_move('X'))
                print()

            else:
                if player2 == "player2":
                    mv2 = int(input("O: Player 2 move: "))
                    print()
                    if self.checker(mv2):
                        continue
                    self.values[mv2 - 1] = 'O'
                else:
                    print("O: Bot move: ", self.bot_move('O'))
                print()
            moves += 1

if __name__ == '__main__':
    games = []
    for count in range(20):
        print("Game: ", count + 1)
        tictactoe = TicTacToe()
        win = tictactoe.play(2)
        if win == 0:
            games.append([f"Game {count + 1}", "Player 1"])
        elif win == 1:
            games.append([f"Game {count + 1}", "Player 2"])
        else:
            games.append([f"Game {count + 1}", "Draw"])
    print(games)
    x_wins = 0
    o_wins = 0
    draws = 0
    for game in games:
        if game[1] == 'Player 1':
            x_wins += 1
        elif game[1] == 'Player 2':
            o_wins += 1
        else:
            draws += 1
    print(f"X win rate: {x_wins / 20 * 100}%")
    print(f"O win rate: {o_wins / 20 * 100}%")
    print(f"Draw rate: {draws / 20 * 100}%")
