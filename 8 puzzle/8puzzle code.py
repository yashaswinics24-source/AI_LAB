class EightPuzzle:
    def __init__(self, start_state, goal_state):
        self.start = tuple(start_state)
        self.goal = tuple(goal_state)
        
    def get_neighbors(self, state):
        neighbors = []
        blank_idx = state.index(0)
        row, col = blank_idx // 3, blank_idx % 3
        
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_blank_idx = new_row * 3 + new_col
                new_state = list(state)
                new_state[blank_idx], new_state[new_blank_idx] = new_state[new_blank_idx], new_state[blank_idx]
                neighbors.append(tuple(new_state))
        return neighbors

    # 1. DEPTH-FIRST SEARCH (DFS) 
    def solve_dfs(self, max_depth=20):
        stack = [(self.start, [self.start])]
        visited = set()
        
        while stack:
            state, path = stack.pop()
            
            if state == self.goal:
                return path
            
            if len(path) > max_depth:
                continue
                
            visited.add(state)
            
            for neighbor in self.get_neighbors(state):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
        return None

    # 2. ITERATIVE DEEPENING SEARCH (IDS) 
    def solve_ids(self, max_max_depth=30):
        for depth in range(max_max_depth):
            result = self._depth_limited_search(self.start, depth, [self.start], set())
            if result is not None:
                return result
        return None

    def _depth_limited_search(self, current_state, limit, path, visited):

        if current_state == self.goal:
            return path
        if limit <= 0:
            return None
            
        visited.add(current_state)
        
        for neighbor in self.get_neighbors(current_state):
            if neighbor not in visited:
                result = self._depth_limited_search(neighbor, limit - 1, path + [neighbor], visited)
                if result is not None:
                    return result
                    
        visited.remove(current_state) 
        return None


def print_solution_sequence(path):
    if not path:
        print("No solution found within the depth limit.")
        return
        
    for step_num, state in enumerate(path):
        print(f"Step {step_num}:")
        for i in range(0, 9, 3):
            print(f" {state[i]} {state[i+1]} {state[i+2]}")
        print("-" * 11)
    
    print(f"Total number of moves: {len(path) - 1}")


def parse_and_validate_input(prompt_text):
    while True:
        try:
            user_str = input(prompt_text).strip()
            board = [int(x) for x in user_str.split()]
            
            if len(board) != 9:
                print("Error: You must enter exactly 9 numbers.")
                continue
            if sorted(board) != list(range(9)):
                print("Error: The input must contain all numbers from 0 to 8 without duplicates.")
                continue
                
            return board
        except ValueError:
            print("Error: Please enter integers only.")


# EXECUTION
if __name__ == "__main__":
    print("=== 8-PUZZLE PROBLEM USER INPUT ===")
    print("Provide 9 numbers from 0 to 8 separated by spaces (0 represents the blank space).")
    print("Example layout format: 1 2 3 4 0 5 7 8 6\n")
  
    initial_board = parse_and_validate_input("Enter the INITIAL state: ")
    
    goal_board = parse_and_validate_input("Enter the GOAL state:    ")
    
    puzzle = EightPuzzle(initial_board, goal_board)
    
    print("\n==============================")
    print("===    SOLVING WITH IDS    ===")
    print("==============================")
    ids_path = puzzle.solve_ids()
    print_solution_sequence(ids_path)

    print("\n==============================")
    print("===    SOLVING WITH DFS    ===")
    print("==============================")
    
    dfs_path = puzzle.solve_dfs(max_depth=15) 
    print_solution_sequence(dfs_path)