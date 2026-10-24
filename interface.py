import pygame
import os

pygame.init()

TILE_SIZE = 64 
UI_HEIGHT = 100  # Extra space at the bottom for our clean dashboard
IMAGES = {}

def load_images():
    image_paths = {
        'O': 'IMAGES/O.jpg',
        'S': 'IMAGES/S.png', 
        'R': 'IMAGES/R.png',
        'B': 'IMAGES/B.png',
        '.': 'IMAGES/R.png', 
        '*': 'IMAGES/Bo.png'
    }
    
    for char, filename in image_paths.items():
        if os.path.exists(filename):
            img = pygame.image.load(filename).convert_alpha()
            img = pygame.transform.scale(img, (TILE_SIZE, TILE_SIZE))
            IMAGES[char] = img
        else:
            print(f"Warning: Could not find '{filename}'")

def draw_board(screen, grid, step_count=0, total_steps=0, algo_name="", bfs_time=0.0, astar_time=0.0):
    # 1. Draw the game board
    for row_index, row in enumerate(grid):
        for col_index, char in enumerate(row):
            x_pos = col_index * TILE_SIZE
            y_pos = row_index * TILE_SIZE
            
            pygame.draw.rect(screen, (255, 255, 255), (x_pos, y_pos, TILE_SIZE, TILE_SIZE))
            pygame.draw.rect(screen, (240, 240, 240), (x_pos, y_pos, TILE_SIZE, TILE_SIZE), 1)
            
            if char in IMAGES:
                screen.blit(IMAGES[char], (x_pos, y_pos))

    # 2. Draw the Dashboard UI at the bottom
    board_height = len(grid) * TILE_SIZE
    screen_width = len(grid[0]) * TILE_SIZE
    
    # Dark panel background and a subtle border line
    pygame.draw.rect(screen, (30, 30, 34), (0, board_height, screen_width, UI_HEIGHT))
    pygame.draw.line(screen, (70, 70, 80), (0, board_height), (screen_width, board_height), 2)

    # Clean Typography
    font_title = pygame.font.SysFont('Segoe UI', 20, bold=True)
    font_text = pygame.font.SysFont('Segoe UI', 16, bold=True)
    
    # Left Column: Simulation Status
    title_surf = font_title.render(f"Solving with {algo_name}", True, (255, 255, 255))
    step_surf = font_text.render(f"Step: {step_count} / {total_steps}", True, (180, 180, 190))
    
    # Right Column: Performance Comparison
    vs_title = font_text.render("Performance Comparison:", True, (255, 215, 0)) # Gold accent
    bfs_surf = font_text.render(f"BFS: {bfs_time:.4f} sec", True, (255, 100, 100)) # Red
    astar_surf = font_text.render(f"A*:  {astar_time:.4f} sec", True, (100, 255, 100)) # Green
    
    # Responsive positioning (keeps the right column from squishing on small levels)
    right_col_x = max(200, screen_width - 220)
    
    screen.blit(title_surf, (20, board_height + 15))
    screen.blit(step_surf, (20, board_height + 50))
    
    screen.blit(vs_title, (right_col_x, board_height + 15))
    screen.blit(bfs_surf, (right_col_x, board_height + 40))
    screen.blit(astar_surf, (right_col_x, board_height + 65))

    pygame.display.flip()