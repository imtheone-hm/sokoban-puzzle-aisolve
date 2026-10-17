class Sokoban:
    def __init__(self, grid):
        self.grid = tuple(tuple(row) for row in grid)
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])
        self.player = None

        for r in range(self.rows):
            for c in range(self.cols):
            
                if self.grid[r][c] in ('R', '.'): 
                    self.player = (r, c)
                    break 
        
            if self.player:
                break

    def is_Goal(self):
        for r in self.grid :
            if 'B' in r :
                return False
        return True

    def successorFunction(self):
        successors = []
        actions = {
            'UP': (-1, 0),
            'DOWN': (1, 0),
            'LEFT': (0, -1),
            'RIGHT': (0, 1)
        }
        
        pr, pc = self.player
        
        for action_name, (dr, dc) in actions.items():
            new_r = pr + dr
            new_c = pc + dc
            target_cell = self.grid[new_r][new_c]
            
            
            if target_cell in (' ', 'S'):
                new_grid = [list(row) for row in self.grid]
       
                new_grid[pr][pc] = ' ' if self.grid[pr][pc] == 'R' else 'S'
                
                new_grid[new_r][new_c] = 'R' if target_cell == ' ' else '.'
                
                new_state = Sokoban(new_grid)
                successors.append((action_name, new_state))
                
            elif target_cell in ('B', '*'):
                br = new_r + dr
                bc = new_c + dc
                push_target = self.grid[br][bc]
                
                if push_target in (' ', 'S'):
                    new_grid = [list(row) for row in self.grid]  
                    new_grid[pr][pc] = ' ' if self.grid[pr][pc] == 'R' else 'S'
                    new_grid[new_r][new_c] = 'R' if target_cell == 'B' else '.'
                    new_grid[br][bc] = 'B' if push_target == ' ' else '*'
                    
                    
                    new_state = Sokoban(new_grid)
                    successors.append((action_name, new_state))
                    
        return successors             
