import random
from Board import Board

class Ships:
    def __init__(self, board, size):
        self.size = size
        self.board = board
        self.BOARD_SIZE = len(board.board)
        self.place_ship()
        

    def getSize(self):
        return self.size

    def getPosition(self):
        return self.positions

    def place_ship(self):
        while True:
            # Random orientation
            horizontal = random.choice([True, False])

            if horizontal:
                row = random.randint(0, self.BOARD_SIZE - 1)
                col = random.randint(0, self.BOARD_SIZE - self.size)
            else:
                row = random.randint(0, self.BOARD_SIZE - self.size)
                col = random.randint(0, self.BOARD_SIZE - 1)

            # Check for overlap
            valid = True
            for i in range(self.size):
                r = row if horizontal else row + i
                c = col + i if horizontal else col
                if self.board.board[r][c] != 0:
                    valid = False
                    break

            if not valid:
                continue  # ship doesn’t fit → try again

            # Place ship
            positions = []
            for i in range(self.size):
                r = row if horizontal else row + i
                c = col + i if horizontal else col
                self.board.board[r][c] = 1
                positions.append((r,c))

            self.positions = positions
            break  # placement successful


