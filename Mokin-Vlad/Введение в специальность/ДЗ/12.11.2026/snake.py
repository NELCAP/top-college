import pygame
import random

pygame.init()

# настройки окна
width = 600
height = 460
cell = 20

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 36)

# цвета
bg_color = (25, 29, 36)
border_color = (60, 70, 85)
snake_color = (46, 204, 113)
head_color = (39, 174, 96)
food_color = (231, 76, 60)
gold_color = (241, 196, 15)
white = (255, 255, 255)

best_score = 0


def new_food(snake):
    cols = width // cell
    rows = height // cell
    while True:
        fx = random.randint(0, cols - 1) * cell
        fy = random.randint(0, rows - 1) * cell
        if [fx, fy] not in snake:
            return fx, fy


def game():
    global best_score

    x = 300
    y = 220
    dx = cell
    dy = 0

    snake = [[x, y], [x - cell, y], [x - cell * 2, y]]
    score = 0
    speed = 9
    paused = False
    game_over = False

    food_x, food_y = new_food(snake)

    while True:
        changed = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_over:
                    paused = not paused

                if not game_over and not paused and not changed:
                    if event.key == pygame.K_LEFT and dx == 0:
                        dx = -cell
                        dy = 0
                        changed = True
                    elif event.key == pygame.K_RIGHT and dx == 0:
                        dx = cell
                        dy = 0
                        changed = True
                    elif event.key == pygame.K_UP and dy == 0:
                        dx = 0
                        dy = -cell
                        changed = True
                    elif event.key == pygame.K_DOWN and dy == 0:
                        dx = 0
                        dy = cell
                        changed = True
                elif game_over:
                    if event.key == pygame.K_r:
                        game()
                        return
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        return

        if not game_over and not paused:
            x += dx
            y += dy

            if x < 0 or x >= width or y < 0 or y >= height:
                game_over = True

            head = [x, y]
            if head in snake:
                game_over = True

            if not game_over:
                snake.insert(0, head)
                if x == food_x and y == food_y:
                    food_x, food_y = new_food(snake)
                    score += 1
                    if score > best_score:
                        best_score = score
                    if score % 3 == 0 and speed < 20:
                        speed += 1
                else:
                    snake.pop()

        screen.fill(bg_color)

        # рамка по краям поля
        pygame.draw.rect(screen, border_color, (0, 0, width, height), 2)

        # еда
        pygame.draw.rect(screen, food_color, (food_x + 1, food_y + 1, cell - 2, cell - 2))

        # змейка
        for i in range(len(snake)):
            if i == 0:
                color = head_color
            else:
                color = snake_color
            pygame.draw.rect(screen, color, (snake[i][0] + 1, snake[i][1] + 1, cell - 2, cell - 2))

        # счёт и рекорд
        score_txt = font.render("Счёт: " + str(score), True, white)
        best_txt = font.render("Рекорд: " + str(best_score), True, gold_color)
        screen.blit(score_txt, (12, 10))
        screen.blit(best_txt, (470, 10))

        if paused:
            p_txt = big_font.render("ПАУЗА", True, gold_color)
            screen.blit(p_txt, (240, 200))

        if game_over:
            screen.fill(bg_color)
            t1 = big_font.render("Игра окончена!", True, food_color)
            t2 = font.render("Счёт: " + str(score) + "   Рекорд: " + str(best_score), True, white)
            t3 = font.render("R - заново, Q - выход", True, white)
            screen.blit(t1, (180, 150))
            screen.blit(t2, (195, 205))
            screen.blit(t3, (195, 250))

        pygame.display.flip()
        clock.tick(speed)


game()
