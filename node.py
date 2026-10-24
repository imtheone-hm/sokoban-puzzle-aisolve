class Node:
    def __init__(self, state, parent=None, action=None):
        self.state = state
        self.parent = parent
        self.action = action
        
        if self.parent is not None:
            self.g = self.parent.g + 1
        else:
            self.g = 0
            
        self.f = 0 

    def setF(self, heuristic_value):
        """Calculates the fitness function f = g + h"""
        self.f = self.g + heuristic_value

    def __lt__(self, other):
        """Allows the Priority Queue to sort nodes by their 'f' score."""
        return self.f < other.f

    def getPath(self):
        states = []
        current_node = self 
        while current_node:
           states.append(current_node.state) 
           current_node = current_node.parent 
        states.reverse()
        return states

    def getSolution(self):
        actions = []
        current_node = self 
        while current_node.parent:
            actions.append(current_node.action) 
            current_node = current_node.parent 
        actions.reverse()
        return actions