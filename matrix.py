from collections import deque

def is_valid_move(matrix, sofa_pos, direction):
    # Check if the new position is valid
    new_pos = (sofa_pos[0] + direction[0], sofa_pos[1] + direction[1])
    if new_pos[0] < 0 or new_pos[0] >= len(matrix) or new_pos[1] < 0 or new_pos[1] >= len(matrix[0]):
        return False
    if matrix[new_pos[0]][new_pos[1]] == 'H':
        return False
    return True

def bfs(matrix, sofa_pos, target_pos):
    queue = deque([(sofa_pos, 0)])  # (position, steps)
    visited = set([sofa_pos])
    while queue:
        pos, steps = queue.popleft()
        if pos == target_pos:
            return steps
        # Explore possible movements
        for direction in [(0, 1), (0, -1), (1, 0), (-1, 0)]:  # right, left, down, up
            new_pos = (pos[0] + direction[0], pos[1] + direction[1])
            if is_valid_move(matrix, pos, direction) and new_pos not in visited:
                queue.append((new_pos, steps + 1))
                visited.add(new_pos)
        # Explore rotation
        if can_rotate(matrix, pos):
            new_pos = rotate_sofa(matrix, pos)
            if new_pos not in visited:
                queue.append((new_pos, steps + 1))
                visited.add(new_pos)
    return "Impossible"

def can_rotate(matrix, sofa_pos):
    # Check if the sofa can be rotated
    # ...
    pass

def rotate_sofa(matrix, sofa_pos):
    # Rotate the sofa
    # ...
    pass

def solve(matrix):
    sofa_pos = find_sofa(matrix)
    target_pos = find_target(matrix)
    return bfs(matrix, sofa_pos, target_pos)

def find_sofa(matrix):
    # Find the sofa's initial position
    # ...
    pass

def find_target(matrix):
    # Find the target position
    # ...
    pass

# Read input
rows, cols = map(int, input().split())
matrix = []
for _ in range(rows):
    row = input().replace(" ", "")
    matrix.append(list(row))
# Solve
result = solve(matrix)
print(result)
