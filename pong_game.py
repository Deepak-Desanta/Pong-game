import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong: Player vs Player")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Paddle
PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
player1_paddle = pygame.Rect(10, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
player2_paddle = pygame.Rect(WIDTH-20, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
PADDLE_SPEED = 5

# Ball
BALL_SIZE = 15
ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)
ball_speed_x = random.choice([4, -4])
ball_speed_y = random.choice([4, -4])

# Score
player1_score = 0
player2_score = 0
font = pygame.font.Font(None, 50)

# Clock
clock = pygame.time.Clock()

# Game state
game_active = True

# Functions
def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH//2, HEIGHT//2)
    ball_speed_x = random.choice([4, -4])
    ball_speed_y = random.choice([4, -4])

def reset_scores():
    global player1_score, player2_score
    player1_score = 0
    player2_score = 0

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if game_active:
        # Player 1 Controls (W/S)
        if keys[pygame.K_w] and player1_paddle.top > 0:
            player1_paddle.y -= PADDLE_SPEED
        if keys[pygame.K_s] and player1_paddle.bottom < HEIGHT:
            player1_paddle.y += PADDLE_SPEED

        # Player 2 Controls (UP/DOWN)
        if keys[pygame.K_UP] and player2_paddle.top > 0:
            player2_paddle.y -= PADDLE_SPEED
        if keys[pygame.K_DOWN] and player2_paddle.bottom < HEIGHT:
            player2_paddle.y += PADDLE_SPEED

        # Ball movement
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # Wall collision
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1

        # Paddle collision & score
        if ball.colliderect(player1_paddle):
            ball_speed_x *= -1
            player1_score += 1
        if ball.colliderect(player2_paddle):
            ball_speed_x *= -1
            player2_score += 1

        # Missed ball: game over
        if ball.left <= 0 or ball.right >= WIDTH:
            game_active = False

    else:
        # Game Over / Retry
        screen.fill(BLACK)
        game_over_text = font.render("Ball Missed!", True, WHITE)
        retry_text = font.render("Press ENTER to Retry", True, WHITE)
        screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//3))
        screen.blit(retry_text, (WIDTH//2 - retry_text.get_width()//2, HEIGHT//2))
        pygame.display.flip()

        if keys[pygame.K_RETURN]:
            reset_ball()
            reset_scores()  # Reset scores for new game
            game_active = True

        continue  # Skip rest until retry

    # Drawing
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player1_paddle)
    pygame.draw.rect(screen, WHITE, player2_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    # Draw score
    player1_text = font.render(f"{player1_score}", True, WHITE)
    player2_text = font.render(f"{player2_score}", True, WHITE)
    screen.blit(player1_text, (WIDTH//4, 20))
    screen.blit(player2_text, (WIDTH*3//4, 20))

    pygame.display.flip()
    clock.tick(90)

