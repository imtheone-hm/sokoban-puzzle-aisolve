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
    def h1(self):
        """Heuristic 1: The number of boxes not yet placed on target spaces."""
        nb_left_blocks = 0
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == 'B':  
                    nb_left_blocks += 1
        return nb_left_blocks

    def h2(self):
        """Heuristic 2: 2 * h1 + Manhattan distance from boxes to nearest targets."""
        nb_left_blocks = self.h1()
        
        boxes = []
        targets = []
        
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] in ('B', '*'):
                    boxes.append((r, c))
                if self.grid[r][c] in ('S', '.', '*'):
                    targets.append((r, c))
                    
        total_manhattan_distance = 0
        
        for br, bc in boxes:
            min_dist = float('inf')
            for tr, tc in targets:
                dist = abs(br - tr) + abs(bc - tc)
                if dist < min_dist:
                    min_dist = dist
            total_manhattan_distance += min_dist
            
        return (2 * nb_left_blocks) + total_manhattan_distance       
def h3(self):
        """Heuristic 3: h2 + Manhattan distance from player to the nearest unplaced box."""
        base_h2 = self.h2()
        
        # Get the player's current coordinates
        pr, pc = self.player
        
        unplaced_boxes = []
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == 'B':  
                    unplaced_boxes.append((r, c))
                    
        # If there are no unplaced boxes, just return the base score
        if not unplaced_boxes:
            return base_h2
            
        min_player_to_box = float('inf')
        
        # Calculate Manhattan distance from the player to the closest unplaced box
        for br, bc in unplaced_boxes:
            dist = abs(pr - br) + abs(pc - bc)
            if dist < min_player_to_box:
                min_player_to_box = dist
                
        return base_h2 + min_player_to_box