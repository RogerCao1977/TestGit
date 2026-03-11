import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game settings
WINDOW_SIZE = 600
CELL_SIZE = 20
CELLS = WINDOW_SIZE // CELL_SIZE

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Initialize display
screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# Font for countdown
font = pygame.font.Font(None, 74)

# Countdown function
def show_countdown():
    for i in range(3, 0, -1):
        screen.fill(BLACK)
        countdown_text = font.render(str(i), True, GREEN)
        text_rect = countdown_text.get_rect(center=(WINDOW_SIZE//2, WINDOW_SIZE//2))
        screen.blit(countdown_text, text_rect)
        pygame.display.flip()
        pygame.time.wait(1000)  # Wait 1 second

    # Show "GO!"
    screen.fill(BLACK)
    go_text = font.render("GO!", True, GREEN)
    go_rect = go_text.get_rect(center=(WINDOW_SIZE//2, WINDOW_SIZE//2))
    screen.blit(go_text, go_rect)
    pygame.display.flip()
    pygame.time.wait(500)  # Wait 0.5 seconds

# Snake initial position
snake = [(CELLS//2, CELLS//2)]
direction = (1, 0)

# Food position
food = (random.randint(0, CELLS-1), random.randint(0, CELLS-1))

# Show countdown before starting game
show_countdown()

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    # Move snake
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    
    # Check wall collision
    if head[0] < 0 or head[0] >= CELLS or head[1] < 0 or head[1] >= CELLS:
        pygame.quit()
        sys.exit()
    
    # Check self collision
    if head in snake:
        pygame.quit()
        sys.exit()
    
    snake.insert(0, head)
    
    # Check food collision
    if head == food:
        food = (random.randint(0, CELLS-1), random.randint(0, CELLS-1))
    else:
        snake.pop()
    
    # Draw everything
    screen.fill(BLACK)
    
    # Draw snake
    for segment in snake:
        pygame.draw.rect(screen, GREEN, (segment[0]*CELL_SIZE, segment[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    
    # Draw food
    pygame.draw.rect(screen, RED, (food[0]*CELL_SIZE, food[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    
    pygame.display.flip()
    clock.tick(10)