import pygame
import heapq
import time
from collections import deque
from sokoban import Sokoban
from node import Node
from interface import draw_board, TILE_SIZE, load_images, UI_HEIGHT

def breadthFirstSearch(initial_grid):
    start_state = Sokoban(initial_grid)
    root_node = Node(state=start_state)
    
    if root_node.state.is_Goal():
        return root_node
        
    frontier = deque([root_node])
    explored = {root_node.state.grid}
    
    while frontier:
        current_node = frontier.popleft()
        successors = current_node.state.successorFunction()
        
        for action, new_state in successors:
            if new_state.grid not in explored:
                explored.add(new_state.grid)
                child_node = Node(state=new_state, parent=current_node, action=action)
                
                if child_node.state.is_Goal():
                    return child_node
                    
                frontier.append(child_node)
                
    return None

def aStarSearch(initial_grid, heuristic='h2'):
    start_state = Sokoban(initial_grid)
    root_node = Node(state=start_state)
    
    if heuristic == 'h1':
        root_node.setF(start_state.h1())
    elif heuristic == 'h3':
        root_node.setF(start_state.h3())
    else:
        root_node.setF(start_state.h2())
        
    if root_node.state.is_Goal():
        return root_node
        
    frontier = []
    heapq.heappush(frontier, root_node)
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
            elif heuristic == 'h3':
                child_node.setF(new_state.h3())
            else:
                child_node.setF(new_state.h2())
                
            if new_state.grid not in explored or child_node.g < explored[new_state.grid]:
                explored[new_state.grid] = child_node.g
                heapq.heappush(frontier, child_node)
                
    return None

def load_levels(filename):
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
        
        start_bfs = time.time()
        bfs_node = breadthFirstSearch(grid)
        bfs_time = time.time() - start_bfs
        
        start_astar = time.time()
        astar_node = aStarSearch(grid, heuristic='h3')
        astar_time = time.time() - start_astar
        
        print(f"Performance -> BFS Time: {bfs_time:.4f}s | A* Time: {astar_time:.4f}s")
        
        if astar_node is not None:
            winning_states = astar_node.getPath()
            total_steps = len(winning_states) - 1
            print(f"Success! Found a solution in {total_steps} steps.")
            
            # Add UI_HEIGHT to the screen's total height
            screen_width = len(grid[0]) * TILE_SIZE
            screen_height = (len(grid) * TILE_SIZE) + UI_HEIGHT
            screen = pygame.display.set_mode((screen_width, screen_height))
            pygame.display.set_caption(f"Sokoban AI Solver - Level {level_number}")
            
            for step, node_state in enumerate(winning_states):
                pygame.event.pump()
                
                # THIS IS THE FIXED LINE: Pass all the correct dashboard variables
                draw_board(screen, node_state.grid, step_count=step, total_steps=total_steps, 
                           algo_name="A* (h3)", bfs_time=bfs_time, astar_time=astar_time)
                
                pygame.time.delay(500)
                
            print("Level complete! Press SPACE to load the next level.")
            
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
                print(f"No solution found for Level {level_number}.")
            
    print("You have finished all the levels!")
    pygame.quit()