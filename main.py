import pygame
import heapq  # Replaces deque for A* Priority Queue
from sokoban import Sokoban
from node import Node
from interface import draw_board, TILE_SIZE, load_images

def aStarSearch(initial_grid, heuristic='h2'):
    start_state = Sokoban(initial_grid)
    root_node = Node(state=start_state)
    
    # Calculate initial f score based on chosen heuristic
    if heuristic == 'h1':
        root_node.setF(start_state.h1())
    else:
        root_node.setF(start_state.h2())
        
    if root_node.state.is_Goal():
        return root_node
        
    # A* uses a Priority Queue (heapq) to always explore the lowest 'f' score first
    frontier = []
    heapq.heappush(frontier, root_node)
    
    # Dictionary to track the lowest 'g' cost found for any specific grid layout
    explored = {root_node.state.grid: root_node.g}
    
    while frontier:
        current_node = heapq.heappop(frontier)
        
        if current_node.state.is_Goal():
            return current_node
            
        successors = current_node.state.successorFunction()
        
        for action, new_state in successors:
            child_node = Node(state=new_state, parent=current_node, action=action)
            
            if heuristic == 'h1':
                child_node.setF(new_state.h1())
            else:
                child_node.setF(new_state.h2())
                
            # Only explore this state if we haven't seen it, OR if we found a faster way to it
            if new_state.grid not in explored or child_node.g < explored[new_state.grid]:
                explored[new_state.grid] = child_node.g
                heapq.heappush(frontier, child_node)
                
    return None

def load_levels(filename):
    """Reads a text file and converts it into a list of grids."""
    levels = []
    current_grid = []
    
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip('\n') 
            if line == '---':
                if current_grid:
                    levels.append(current_grid)
                    current_grid = []
            elif line:
                current_grid.append(list(line)) 
                
    if current_grid: 
        levels.append(current_grid)
        
    return levels

if __name__ == "__main__":
    all_levels = load_levels('levels.txt')
    
    pygame.init()
    pygame.display.set_mode((100, 100))
    load_images()
    
    for level_index, grid in enumerate(all_levels):
        level_number = level_index + 1
        print(f"\n--- Loading Level {level_number} ---")
        print("Starting A* search...")  
        
        final_node = aStarSearch(grid, heuristic='h3')
        
        if final_node is not None:
            winning_states = final_node.getPath()
            print(f"Success! Found a solution in {len(winning_states) - 1} steps.")
            
            screen_width = len(grid[0]) * TILE_SIZE
            screen_height = len(grid) * TILE_SIZE
            screen = pygame.display.set_mode((screen_width, screen_height))
            pygame.display.set_caption(f"Sokoban AI Solver - Level {level_number}")
            
            for node_state in winning_states:
                pygame.event.pump()
                draw_board(screen, node_state.grid)
                pygame.time.delay(500)
                
            print("Level complete! Press SPACE in the Pygame window to load the next level.")
            
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            waiting = False
                            
        else:
            print(f"No solution found for Level {level_number}. The puzzle is impossible.")
            
    print("You have finished all the levels!")
    pygame.quit()