'''***********************************************************
              PLATFORMER GAME WITH ANIMATED PLAYER
 ************************************************************
 This program uses the Pygame library to create a simple
 2D platformer where a player can move left, right, and jump.
 The world is made of tiles, and the background scrolls slowly
 to simulate movement or depth.
*************************************************************

cd ~/Desktop/code
python3 -m venv venv
python3 -m venv venv
source venv/bin/activate
(venv) gtz@gtz-Latitude-7400:~/Desktop/code$
pip install pygame
Successfully installed pygame-2.6.1
python3 Mygame.py
deactivate
'''
# --- 1. IMPORT PYGAME LIBRARY ---
import pygame  # This is the main game library used for graphics, input, and sound.

# --- 2. INITIALIZE PYGAME ---
pygame.init()  # You must call this before using any Pygame functions.

# --- 3. BASIC CONFIGURATION ---
TILE_SIZE = 50              # Each block (tile) in the world is 50x50 pixels.
WIDTH, HEIGHT = 1000, 1000  # Screen resolution in pixels.
screen = pygame.display.set_mode((WIDTH, HEIGHT))  # Create a game window.
pygame.display.set_caption("Platformer with Animated Player")  # Window title.
clock = pygame.time.Clock()  # Used to control the frame rate (FPS).

# ============================================================
# 4. LOAD IMAGES USED IN THE GAME
# ============================================================

images = {
    "bg": pygame.image.load("img/sky.png").convert(),  # Background image
    "sun": pygame.image.load("img/sun.png").convert_alpha(),  # Sun (with transparency)
    1: pygame.transform.scale(pygame.image.load("img/dirt.png"), (TILE_SIZE, TILE_SIZE)),  # Dirt tile
    2: pygame.transform.scale(pygame.image.load("img/grass.png"), (TILE_SIZE, TILE_SIZE))  # Grass tile
}

images["bg"] = pygame.transform.scale(images["bg"], (WIDTH, HEIGHT))

# ============================================================
# 5. WORLD DATA MATRIX
# ============================================================
world_data = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0],
    [1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,0,0,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1],
    [1,0,0,0,0,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

# ============================================================
# 6. CREATE WORLD TILE OBJECTS
# ============================================================
tiles = [
    (images[tile], pygame.Rect(col*TILE_SIZE, row*TILE_SIZE, TILE_SIZE, TILE_SIZE))
    for row, line in enumerate(world_data)
    for col, tile in enumerate(line)
    if tile in images
]

# ============================================================
# 7. HELPER FUNCTION TO DRAW GRID (OPTIONAL)
# ============================================================
def draw_grid():
    for i in range(0, WIDTH, TILE_SIZE):
        pygame.draw.line(screen, (255,255,255), (i,0), (i,HEIGHT))
        pygame.draw.line(screen, (255,255,255), (0,i), (WIDTH,i))

# ============================================================
# 8. BACKGROUND ANIMATION SETTINGS
# ============================================================
scroll = 0
scroll_speed = 0.3

# ============================================================
# 9. PLAYER SETTINGS AND PHYSICS VARIABLES
# ============================================================
player_x, player_y = 200, 200
player_vel_y = 0
player_speed = 5
gravity = 0.5
jump_power = -10
on_ground = False
facing_right = True
player_frame = 0
player_frame_speed = 0.15

# ============================================================
# 10. LOAD PLAYER IMAGES
# ============================================================
player_idle = pygame.image.load("img/player/idle.png").convert_alpha()
player_run = [pygame.image.load(f"img/player/run{i}.png").convert_alpha() for i in range(1,4)]
player_jump = pygame.image.load("img/player/jump.png").convert_alpha()
player_image = player_idle

# ============================================================
# FUNCTION: CHANGE PLAYER SIZE
# ============================================================
def set_player_scale(scale):
    """Resize all player images by a given scale factor."""
    global player_idle, player_run, player_jump
    w, h = player_idle.get_size()
    player_idle = pygame.transform.scale(player_idle, (int(w * scale), int(h * scale)))
    player_run = [pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale))) for img in player_run]
    w, h = player_jump.get_size()
    player_jump = pygame.transform.scale(player_jump, (int(w * scale), int(h * scale)))

set_player_scale(0.5)

# ============================================================
# 11. MAIN GAME LOOP
# ============================================================
run = True
while run:
    clock.tick(60)
    screen.fill((0,0,0))

    # --- BACKGROUND SCROLLING ---
    screen.blit(images["bg"], (scroll, 0))
    screen.blit(images["bg"], (scroll + WIDTH, 0))
    scroll -= scroll_speed
    if abs(scroll) > WIDTH:
        scroll = 0

    # --- DRAW SUN ---
    screen.blit(images["sun"], (100, 100))

    # --- DRAW WORLD ---
    for img, rect in tiles:
        screen.blit(img, rect)

    # --- GRID (DEBUG) ---
    draw_grid()

    # ========================================================
    # PLAYER INPUT
    # ========================================================
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed
    if keys[pygame.K_SPACE] and on_ground:
        player_vel_y = jump_power
        on_ground = False

    # ========================================================
    # PHYSICS
    # ========================================================
    player_vel_y += gravity
    player_y += player_vel_y

    # ========================================================
    # COLLISIONS
    # ========================================================
    on_ground = False
    player_rect = pygame.Rect(player_x, player_y, player_idle.get_width(), player_idle.get_height())
    for _, tile_rect in tiles:
        if player_rect.colliderect(tile_rect):
            if player_vel_y > 0 and player_rect.bottom <= tile_rect.bottom:
                player_y = tile_rect.top - player_rect.height
                player_vel_y = 0
                on_ground = True

    # ========================================================
    # ANIMATION
    # ========================================================
    if not on_ground:
        player_image = player_jump
    else:
        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
            player_frame += player_frame_speed
            if player_frame >= len(player_run):
                player_frame = 0
            player_image = player_run[int(player_frame)]
        else:
            player_image = player_idle

    # ========================================================
    # FLIP PLAYER
    # ========================================================
    if keys[pygame.K_LEFT]:
        facing_right = False
    elif keys[pygame.K_RIGHT]:
        facing_right = True

    if not facing_right:
        player_image = pygame.transform.flip(player_image, True, False)

    # ========================================================
    # DRAW PLAYER
    # ========================================================
    screen.blit(player_image, (player_x, player_y))

    # ========================================================
    # EVENTS
    # ========================================================
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    # ========================================================
    # UPDATE SCREEN
    # ========================================================
    pygame.display.flip()

# ============================================================
# 20. EXIT GAME
# ============================================================
pygame.quit()
