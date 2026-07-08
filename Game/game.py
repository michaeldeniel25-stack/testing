import sys
import pygame

# 1. Initialize Pygame modules
pygame.init()

# 2. Window Configurations
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My First Pygame Application")

# 3. Game Clock (Manages frame rate)
clock = pygame.time.Clock()
FPS = 60

# 4. Game Entities / State Variables
player_color = (0, 128, 255)  # RGB Blue
player_width = 50
player_height = 50

# Initial player coordinates (Centered)
player_x = (SCREEN_WIDTH - player_width) // 2
player_y = (SCREEN_HEIGHT - player_height) // 2
player_speed = 5

# 5. Core Game Loop
running = True
while running:
    # --- A. Event Handling Queue ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- B. Real-time Input Checking & Game Logic ---
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_x += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_y -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_y += player_speed

    # Prevent player from moving off-screen (Window Boundaries)
    player_x = max(0, min(player_x, SCREEN_WIDTH - player_width))
    player_y = max(0, min(player_y, SCREEN_HEIGHT - player_height))

    # --- C. Drawing and Rendering ---
    # Clear the screen with a background color (RGB Black)
    screen.fill((0, 0, 0))

    # Construct the player rectangle shape
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
    
    # Draw the rectangle onto our screen canvas
    pygame.draw.rect(screen, player_color, player_rect)

    # Push the fully drawn frame to the monitor display
    pygame.display.flip()

    # --- D. Maintain Frame Rate ---
    clock.tick(FPS)

# 6. Clean Shutdown Sequence
pygame.quit()
sys.exit()