import pygame
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Game objects
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 100
BALL_SIZE = 20

# Positions
paddle1 = pygame.Rect(50, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
paddle2 = pygame.Rect(WIDTH-65, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)

paddle1_speed = 0
paddle2_speed = 0
ball_speed_x = 5
ball_speed_y = 5

# Main game loop
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Paddle Movement
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                paddle1_speed = -7
            if event.key == pygame.K_s:
                paddle1_speed = 7
            if event.key == pygame.K_UP:
                paddle2_speed = -7
            if event.key == pygame.K_DOWN:
                paddle2_speed = 7
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w or event.key == pygame.K_s:
                paddle1_speed = 0
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                paddle2_speed = 0

    # Move Paddles
    paddle1.y += paddle1_speed
    paddle2.y += paddle2_speed

    # Prevent paddles from going out of bounds
    paddle1.y = max(paddle1.y, 0)
    paddle1.y = min(paddle1.y, HEIGHT - PADDLE_HEIGHT)
    paddle2.y = max(paddle2.y, 0)
    paddle2.y = min(paddle2.y, HEIGHT - PADDLE_HEIGHT)

    # Move Ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Collisions with top/bottom
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1
    # Collisions with paddles
    if ball.colliderect(paddle1) or ball.colliderect(paddle2):
        ball_speed_x *= -1

    # Reset ball if it goes off screen
    if ball.left <= 0 or ball.right >= WIDTH:
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1
        ball_speed_y *= -1

    # Draw everything
    SCREEN.fill(BLACK)
    pygame.draw.rect(SCREEN, WHITE, paddle1)
    pygame.draw.rect(SCREEN, WHITE, paddle2)
    pygame.draw.ellipse(SCREEN, WHITE, ball)
    pygame.draw.aaline(SCREEN, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    pygame.display.flip()
    clock.tick(60)