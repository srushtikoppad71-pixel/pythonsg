import random
import sys
import pygame

pygame.init()

# Grid and display settings
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
FPS = 12

# Colors (R, G, B)
BG_COLOR = (18, 18, 18)
GRID_COLOR = (28, 28, 28)
BODY_COLOR = (46, 204, 113)
HEAD_COLOR = (88, 214, 141)
FOOD_COLOR = (231, 76, 60)
TEXT_COLOR = (236, 240, 241)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Snake Game")
clock = pygame.time.Clock()
hud_font = pygame.font.SysFont("arial", 24, bold=True)
over_font = pygame.font.SysFont("arial", 42, bold=True)


def random_food_position(snake):
    while True:
        pos = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE),
        )
        if pos not in snake:
            return pos


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))


def new_game():
    start_x = (WIDTH // 2 // CELL_SIZE) * CELL_SIZE
    start_y = (HEIGHT // 2 // CELL_SIZE) * CELL_SIZE
    snake = [
        (start_x, start_y),
        (start_x - CELL_SIZE, start_y),
        (start_x - 2 * CELL_SIZE, start_y),
    ]
    direction = (CELL_SIZE, 0)
    food = random_food_position(snake)
    return snake, direction, food, 0, False


def main():
    snake, direction, food, score, game_over = new_game()

    while True:
        next_direction = direction

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if game_over and event.key == pygame.K_r:
                    snake, direction, food, score, game_over = new_game()
                    next_direction = direction
                elif not game_over:
                    if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, CELL_SIZE):
                        next_direction = (0, -CELL_SIZE)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -CELL_SIZE):
                        next_direction = (0, CELL_SIZE)
                    elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (CELL_SIZE, 0):
                        next_direction = (-CELL_SIZE, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-CELL_SIZE, 0):
                        next_direction = (CELL_SIZE, 0)

        if not game_over:
            direction = next_direction
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            hit_wall = (
                new_head[0] < 0
                or new_head[0] >= WIDTH
                or new_head[1] < 0
                or new_head[1] >= HEIGHT
            )
            hit_self = new_head in snake

            if hit_wall or hit_self:
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = random_food_position(snake)
                else:
                    snake.pop()

        screen.fill(BG_COLOR)
        draw_grid()

        pygame.draw.rect(screen, FOOD_COLOR, (food[0], food[1], CELL_SIZE, CELL_SIZE), border_radius=4)

        for i, (x, y) in enumerate(snake):
            color = HEAD_COLOR if i == 0 else BODY_COLOR
            pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE), border_radius=3)

        score_surf = hud_font.render(f"Score: {score}", True, TEXT_COLOR)
        screen.blit(score_surf, (12, 10))

        if game_over:
            over_surf = over_font.render("GAME OVER", True, FOOD_COLOR)
            restart_surf = hud_font.render("Press R to Restart", True, TEXT_COLOR)
            screen.blit(
                over_surf,
                (WIDTH // 2 - over_surf.get_width() // 2, HEIGHT // 2 - 45),
            )
            screen.blit(
                restart_surf,
                (WIDTH // 2 - restart_surf.get_width() // 2, HEIGHT // 2 + 10),
            )

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()