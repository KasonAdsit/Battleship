import pygame
from Board import Board
from Ships import Ships

pygame.init()

board = Board()
for i in board.board:
    print(i)

print('\n\n')

ships = {}

Carrier = Ships(board, 5)
ships["Carrier"] = Carrier

Battleship = Ships(board, 4)
ships["Battleship"] = Battleship

Cruiser = Ships(board, 3)
ships["Cruiser"] = Cruiser

Submarine = Ships(board, 3)
ships["Submarine"] = Submarine

Destroyer = Ships(board, 2)
ships["Destroyer"] = Destroyer


for i in board.board:
    print(i)

print('\n\n')

for i in ships:
    print(f"{i} size: {ships[i].getSize()}")
    print(f"{i} position: {ships[i].getPosition()}")
    print()



# Get the primary desktop resolution
screen_width, screen_height = pygame.display.get_desktop_sizes()[0]

# Scale to 80%
win_width = int(screen_width * 0.8)
win_height = int(screen_height * 0.8)


grid_size = 10
cell_w = win_width // grid_size
cell_h = win_height // grid_size

screen = pygame.display.set_mode((win_width, win_height))

click_processed = False
running = True 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if click_processed:
                mx, my = event.pos
                gx = mx // cell_w
                gy = my // cell_h
                print("Clicked:", gx, gy)
                click_processed = True
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            click_processed = False

    # Draw the grid
    screen.fill((30, 30, 30))

    for x in range(grid_size):
        for y in range(grid_size):
            rect = pygame.Rect(x * cell_w, y * cell_h, cell_w, cell_h)
            pygame.draw.rect(screen, (80, 80, 80), rect, 1)

    pygame.display.flip()

pygame.quit()
