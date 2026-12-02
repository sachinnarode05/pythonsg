import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen and grid settings
CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 12

# Colors (R, G, B)
BLACK = (18, 18, 24)
GRID_COLOR = (28, 28, 38)
WHITE = (240, 240, 245)
GREEN = (72, 199, 116)
DARK_GREEN = (46, 158, 86)
RED = (241, 70, 104)
GRAY = (140, 140, 155)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 22, bold=True)
big_font = pygame.font.SysFont("arial", 40, bold=True)


def spawn_food(snake):
    """Return a random grid position not occupied by the snake."""
    while True:
        pos = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1),
        )
        if pos not in snake:
            return pos


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))


def draw_game(snake, food, score, game_over):
    screen.fill(BLACK)
    draw_grid()

    # Draw food
    fx, fy = food
    pygame.draw.rect(
        screen,
        RED,
        (fx * CELL_SIZE + 2, fy * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4),
        border_radius=5,
    )

    # Draw snake
    for index, (sx, sy) in enumerate(snake):
        color = GREEN if index == 0 else DARK_GREEN
        pygame.draw.rect(
            screen,
            color,
            (sx * CELL_SIZE + 1, sy * CELL_SIZE + 1, CELL_SIZE - 2, CELL_SIZE - 2),
            border_radius=4,
        )

    # Draw score
    score_surf = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_surf, (12, 8))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))

        over_surf = big_font.render("GAME OVER", True, RED)
        final_surf = font.render(f"Final Score: {score}", True, WHITE)
        restart_surf = font.render("Press R to Restart or ESC to Quit", True, GRAY)

        screen.blit(over_surf, over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
        screen.blit(final_surf, final_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 5)))
        screen.blit(restart_surf, restart_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 45)))

    pygame.display.flip()


def reset_game():
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
    direction = (1, 0)  # Moving right
    food = spawn_food(snake)
    return snake, direction, food, 0, False


def main():
    snake, direction, food, score, game_over = reset_game()
    next_direction = direction

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                if game_over and event.key == pygame.K_r:
                    snake, direction, food, score, game_over = reset_game()
                    next_direction = direction
                    continue

                if not game_over:
                    if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                        next_direction = (0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                        next_direction = (0, 1)
                    elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                        next_direction = (-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                        next_direction = (1, 0)

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)

            # Check wall or self collision
            hit_wall = (
                new_head[0] < 0
                or new_head[0] >= GRID_WIDTH
                or new_head[1] < 0
                or new_head[1] >= GRID_HEIGHT
            )
            hit_self = new_head in snake[:-1] if new_head != food else new_head in snake

            if hit_wall or hit_self:
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = spawn_food(snake)
                else:
                    snake.pop()

        draw_game(snake, food, score, game_over)
        clock.tick(FPS)


if __name__ == "__main__":
    main()
