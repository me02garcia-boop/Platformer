"""
***********************************************************
          PLATFORMER GAME WITH ANIMATED PLAYER
***********************************************************
This program uses the Pygame library to create a simple
2D platformer where a player can move left, right, and jump.
The world is made of tiles, and the background scrolls slowly
to simulate movement and depth.
***********************************************************
"""

# --- 1. IMPORT PYGAME LIBRARY ---
import pygame

# --- 2. INITIALIZE PYGAME ---
pygame.init()

# --- 3. BASIC CONFIGURATION ---
TILE = 50                             # Each block (tile) is 50x50 pixels
WIDTH = HEIGHT = 1000                 # Screen resolution
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Platformer Game")
clock = pygame.time.Clock()           # Controls the game frame rate (FPS)

# ============================================================
# 4. LOAD IMAGES USED IN THE GAME
# ============================================================

# Helper function: loads and scales images smoothly
def load_scaled(path, size):
    return pygame.transform.smoothscale(
        pygame.image.load(path).convert_alpha(), size
    )

# Load images for background, sun, and tiles
images = {
    "bg": pygame.transform.scale(
        pygame.image.load("img/sky.png").convert(), (WIDTH, HEIGHT)
    ),
    "sun": pygame.image.load("img/sun.png").convert_alpha(),
    1: pygame.transform.scale(
        pygame.image.load("img/dirt.png"), (TILE, TILE)
    ),
    2: pygame.transform.scale(
        pygame.image.load("img/grass.png"), (TILE, TILE)
    ),
}

# ============================================================
# 5. WORLD MAP DATA (LEVEL DESIGN)
# ============================================================
# 0 = empty space
# 1 = dirt tile
# 2 = grass tile

world = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,2,2,2,2,2,2,0,0,0,0,0,0,2,2,2,2,2,2,1],
    [1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,1],
    [1,0,0,0,0,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

# ============================================================
# 6. CREATE TILE OBJECTS
# ============================================================
# Each tile is stored as a tuple: (image, rectangle)
# The rectangle is used for positioning and collision detection.
tiles = [
    (images[t], pygame.Rect(c * TILE, r * TILE, TILE, TILE))
    for r, row in enumerate(world)
    for c, t in enumerate(row)
    if t in images
]

# ============================================================
# 7. PLAYER CLASS
# ============================================================
class Player:
    def __init__(self, pos=(100, 600)):
        """
        Initialize the player object.
        - pos: starting position (x, y).
        Adjusted so the player stands correctly on the ground.
        """
        size = (50, 70)
        self.imgs = {
            "idle": load_scaled("img/player/idle.png", size),
            "jump": load_scaled("img/player/jump.png", size),
            "run": [load_scaled(f"img/player/run{i}.png", size) for i in range(1, 4)]
        }

        # Create a rectangle for position and collision
        self.rect = self.imgs["idle"].get_rect(topleft=pos)

        # --- Physics and movement settings ---
        self.vel_y = 0
        self.speed = 5
        self.gravity = 0.5
        self.jump = -10
        self.on_ground = False
        self.facing = True
        self.frame = 0
        self.frame_speed = 0.15

    def update(self, keys, tiles):
        """Handle player movement, collisions, and animation."""
        dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * self.speed

        # --- Jumping ---
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = self.jump
            self.on_ground = False

        # --- Horizontal movement and collision (X-axis) ---
        self.rect.x += dx
        for _, t in tiles:
            if self.rect.colliderect(t):
                if dx > 0:   # Moving right
                    self.rect.right = t.left
                elif dx < 0:  # Moving left
                    self.rect.left = t.right

        # --- Vertical movement and collision (Y-axis) ---
        self.vel_y += self.gravity
        self.rect.y += self.vel_y
        self.on_ground = False

        for _, t in tiles:
            if self.rect.colliderect(t):
                if self.vel_y > 0:  # Falling
                    self.rect.bottom = t.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:  # Jumping (hitting ceiling)
                    self.rect.top = t.bottom
                    self.vel_y = 0

        # --- Choose animation frame ---
        moving = dx != 0
        if not self.on_ground:
            img = self.imgs["jump"]
        elif moving:
            self.frame = (self.frame + self.frame_speed) % len(self.imgs["run"])
            img = self.imgs["run"][int(self.frame)]
        else:
            img = self.imgs["idle"]

        # --- Flip the sprite when facing left ---
        if dx != 0:
            self.facing = dx > 0
        if not self.facing:
            img = pygame.transform.flip(img, True, False)

        # --- Draw player ---
        screen.blit(img, img.get_rect(midbottom=self.rect.midbottom))


# ============================================================
# 8. INITIALIZE PLAYER AND SCROLL
# ============================================================
player = Player()             # Create the player
scroll = 0                    # Background scroll position
scroll_speed = 0.3            # Scroll speed for parallax effect

# ============================================================
# 9. MAIN GAME LOOP
# ============================================================
running = True
while running:
    clock.tick(60)  # Limit the frame rate to 60 FPS

    # --- Background scrolling ---
    scroll = (scroll - scroll_speed) % WIDTH
    screen.blit(images["bg"], (scroll - WIDTH, 0))
    screen.blit(images["bg"], (scroll, 0))
    screen.blit(images["sun"], (100, 100))

    # --- Draw world tiles ---
    for img, t in tiles:
        screen.blit(img, t)

    # --- Optional grid for debugging ---
    for i in range(0, WIDTH, TILE):
        pygame.draw.line(screen, (255, 255, 255), (i, 0), (i, HEIGHT))
        pygame.draw.line(screen, (255, 255, 255), (0, i), (WIDTH, i))

    # --- Update player ---
    keys = pygame.key.get_pressed()
    player.update(keys, tiles)

    # --- Event handling ---
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    # --- Refresh screen ---
    pygame.display.flip()

# ============================================================
# 10. CLEAN EXIT
# ============================================================
pygame.quit()
