import pygame
import random

# 1. Initialize Pygame
pygame.init()

# 2. Set up the game screen (1080 Wide)
screen_width = 1080
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Snake vs Knife")

# Setup Clock
clock = pygame.time.Clock()

# Setup Fonts
font_score = pygame.font.Font(None, 36)
font_gameover = pygame.font.Font(None, 100)
font_small = pygame.font.Font(None, 50)

# --- NEW: LOAD IMAGES ---
# We use 'try' and 'except' just in case you forget to put the images in the folder
try:
    # 1. Load the Snake (Player)
    snake_raw = pygame.image.load("snake.png")
    snake_img = pygame.transform.scale(snake_raw, (50, 50)) # Resize to 50x50

    # 2. Load the Apple (Coin)
    apple_raw = pygame.image.load("apple.png")
    apple_img = pygame.transform.scale(apple_raw, (30, 30)) # Resize to 30x30

    # 3. Load the Knife (Enemy)
    knife_raw = pygame.image.load("knife.png")
    knife_img = pygame.transform.scale(knife_raw, (50, 50)) # Resize to 50x50
except FileNotFoundError:
    print("ERROR: I can't find the images!")
    print("Make sure you have snake.png, apple.png, and knife.png in the same folder.")
    pygame.quit()
    exit()


# --- VARIABLES ---
player_x = 400
player_y = 300
score = 0
high_score = 0
game_over = False

coin_x = random.randint(0, 1030)
coin_y = random.randint(0, 550)

enemy_x = random.randint(0, 1030)
enemy_y = random.randint(0, 550)
enemy_dx = 5
enemy_dy = 5

# 3. The Game Loop
running = True
while running:
    # --- EVENTS ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- LOGIC SEPARATION ---
    if not game_over:
        
        # 1. Player Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]: player_x += 4
        if keys[pygame.K_LEFT]:  player_x -= 4
        if keys[pygame.K_UP]:    player_y -= 4
        if keys[pygame.K_DOWN]:  player_y += 4

        # Boundaries
        if player_x < 0: player_x = 0
        if player_x > 1030: player_x = 1030 
        if player_y < 0: player_y = 0
        if player_y > 550: player_y = 550

        # 2. Enemy Movement
        enemy_x += enemy_dx
        enemy_y += enemy_dy

        if enemy_x <= 0 or enemy_x >= 1030: enemy_dx *= -1
        if enemy_y <= 0 or enemy_y >= 550: enemy_dy *= -1

        # 3. Collisions
        player_rect = pygame.Rect(player_x, player_y, 50, 50)
        coin_rect = pygame.Rect(coin_x, coin_y, 30, 30)
        enemy_rect = pygame.Rect(enemy_x, enemy_y, 50, 50)

        # Hit Apple (Coin)
        if player_rect.colliderect(coin_rect):
            score += 1
            coin_x = random.randint(0, 1030)
            coin_y = random.randint(0, 550)
            # Make knife faster
            if score % 5 == 0:
                if enemy_dx > 0: enemy_dx += 1
                else: enemy_dx -= 1
                if enemy_dy > 0: enemy_dy += 1
                else: enemy_dy -= 1

        # Hit Knife (Enemy)
        if player_rect.colliderect(enemy_rect):
            game_over = True
            if score > high_score:
                high_score = score

    else:
        # Restart Logic
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]: 
            game_over = False
            score = 0
            player_x = 400
            player_y = 300
            enemy_x = random.randint(0, 1030)
            enemy_y = random.randint(0, 550)
            enemy_dx = 5
            enemy_dy = 5

    # --- DRAWING ---
    screen.fill((0, 0, 0)) # Keep black background, or change to (34, 139, 34) for green grass!

    if not game_over:
        # --- CHANGED: Use screen.blit to draw images ---
        screen.blit(snake_img, (player_x, player_y))  # Draw Snake
        screen.blit(apple_img, (coin_x, coin_y))      # Draw Apple
        screen.blit(knife_img, (enemy_x, enemy_y))    # Draw Knife
        
        score_text = font_score.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        high_score_text = font_score.render(f"High Score: {high_score}", True, (255, 215, 0))
        screen.blit(high_score_text, (850, 10))

    else:
        # Game Over Screen
        text_over = font_gameover.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text_over, (screen_width//2 - text_over.get_width()//2, 100))
        
        text_score = font_small.render(f"Your Score: {score}", True, (255, 255, 255))
        screen.blit(text_score, (screen_width//2 - text_score.get_width()//2, 200))

        text_high = font_small.render(f"High Score: {high_score}", True, (255, 215, 0))
        screen.blit(text_high, (screen_width//2 - text_high.get_width()//2, 250))
        
        text_try = font_small.render("Press Enter to Try Again", True, (0, 255, 0))
        screen.blit(text_try, (screen_width//2 - text_try.get_width()//2, 400))

    pygame.display.update()
    clock.tick(60)

pygame.quit()