import random
import sys

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def print_state(state):
    for i in range(0, 9, 3):
        print(state[i], state[i + 1], state[i + 2])


def read_state():
    # No arguments: random puzzle. Otherwise use the numbers given.
    if len(sys.argv) == 1:
        numbers = list(range(9))
        random.shuffle(numbers)
        return tuple(numbers)
    text = "".join(sys.argv[1:]).replace(" ", "").replace(",", "")
    if sorted(text) != list("012345678"):
        print("Error: give the numbers 0 to 8, each one exactly once.")
        sys.exit(1)
    return tuple(int(c) for c in text)


def is_solvable(state):
    # A 3x3 puzzle is solvable if the number of inversions is even
    tiles = [n for n in state if n != 0]
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1
    return inversions % 2 == 0


def get_neighbors(state):
    # All states we can reach by sliding one cell into the empty place
    zero = state.index(0)
    row, col = zero // 3, zero % 3
    neighbors = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            target = new_row * 3 + new_col
            cells = list(state)
            cells[zero], cells[target] = cells[target], cells[zero]
            neighbors.append(tuple(cells))
    return neighbors


def distance(state):
    # Manhattan distance: the minimum number of moves still needed
    total = 0
    for index, tile in enumerate(state):
        if tile != 0:
            goal = tile - 1
            total += abs(index // 3 - goal // 3) + abs(index % 3 - goal % 3)
    return total


def solve(start):
    # Depth First Search (DFS) that tries all paths and keeps the shortest.
    # The hardest 3x3 puzzle needs 31 moves, so we start with a limit of 32.
    best_length = 32
    best_path = []
    path = []
    reached = {}  # state -> smallest number of moves used to reach it

    def search(state, depth):
        nonlocal best_length, best_path
        # Stop if this path cannot be shorter than the best one
        if depth + distance(state) >= best_length:
            return
        # Stop if we already reached this state with fewer or equal moves
        if state in reached and reached[state] <= depth:
            return
        reached[state] = depth
        if state == GOAL:
            best_length = depth
            best_path = path.copy()
            print(f"Solving in {depth} moves")
            return
        for neighbor in get_neighbors(state):
            path.append(neighbor)
            search(neighbor, depth + 1)
            path.pop()

    search(start, 0)
    return best_path


def main():
    start = read_state()
    print("Initial state of the puzzle:")
    print_state(start)
    print("Solving the puzzle...")
    if not is_solvable(start):
        print("Puzzle is unsolvable!")
        return
    path = solve(start)
    print(f"Shortest path found: {len(path)} moves")
    for number, state in enumerate(path, 1):
        print(f"Step {number}:")
        print_state(state)


if __name__ == "__main__":
    main()