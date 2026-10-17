import pygame
import os

pygame.init()

TILE_SIZE = 64 

IMAGES = {}

def load_images():
    """Loads image files and preserves their transparent backgrounds."""
    image_paths = {
        'O': 'IMAGES/O.jpg',
        'S': 'IMAGES/S.png', 
        'R': 'IMAGES/R.png',
        'B': 'IMAGES/B.png',
        '.': 'IMAGES/Ro.png', 
        '*': 'IMAGES/Bo.png'
    }
    
    for char, filename in image_paths.items():
        if os.path.exists(filename):
            # .convert_alpha() fixes the black background on transparent PNGs
            img = pygame.image.load(filename).convert_alpha()
            img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
            IMAGES[char] = img
        else:
            print(f"Warning: Could not find '{filename}'")

def draw_board(screen, grid):
    """Loops through the grid and draws the floor and images."""
    for row_index, row in enumerate(grid):
        for col_index, char in enumerate(row):
            
            x_pos = col_index * TILE_SIZE
            y_pos = row_index * TILE_SIZE
            
            # 1. ALWAYS draw a white floor tile first (RGB: 255, 255, 255)
            pygame.draw.rect(screen, (255, 255, 255), (x_pos, y_pos, TILE_SIZE, TILE_SIZE))
            
            # Optional: Add a very light gray border so the grid is visible
            pygame.draw.rect(screen, (230, 230, 230), (x_pos, y_pos, TILE_SIZE, TILE_SIZE), 1)
            
            # 2. If this character has an image (Wall, Box, Player, etc.), draw it on top
            if char in IMAGES:
                screen.blit(IMAGES[char], (x_pos, y_pos))

    pygame.display.flip()