def misplaced(state, goal):
    h = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            h += 1
    return h

def manhattan(state, goal):
    h = 0
    for i in range(9):
        if state[i] != 0:
            j = goal.index(state[i])
            h += abs(i // 3 - j // 3)
            h += abs(i % 3 - j % 3)
    return h

def moves(state):
    result = []
    p = state.index(0)
    r = p // 3
    c = p % 3

    if r > 0:
        s = state[:]
        s[p], s[p-3] = s[p-3], s[p]
        result.append(s)

    if r < 2:
        s = state[:]
        s[p], s[p+3] = s[p+3], s[p]
        result.append(s)

    if c > 0:
        s = state[:]
        s[p], s[p-1] = s[p-1], s[p]
        result.append(s)

    if c < 2:
        s = state[:]
        s[p], s[p+1] = s[p+1], s[p]
        result.append(s)
    return result

def astar(start, goal, heuristic):

    OPEN = [[start, 0, heuristic(start, goal), None]]
    CLOSED = []

    while OPEN:
        best = 0
        for i in range(len(OPEN)):
            if OPEN[i][1] + OPEN[i][2] < \
               OPEN[best][1] + OPEN[best][2]:
                best = i

        node = OPEN.pop(best)
        state = node[0]
        g = node[1]
        parent = node[3]

        if state == goal:
            path = [state]
            while parent is not None:
                path.append(parent[0])
                parent = parent[3]
            path.reverse()
            return path

        CLOSED.append(node)
        for new_state in moves(state):
            found = False
            for n in CLOSED:
                if n[0] == new_state:
                    found = True
            if found:
                continue

            new_g = g + 1
            new_h = heuristic(new_state, goal)
            OPEN.append([
                new_state,
                new_g,
                new_h,
                node
            ])
    return None

def display(path, goal, heuristic):
    for i, state in enumerate(path):
        h = heuristic(state, goal)
        g = i
        f = g + h

        print("\nStep", i)
        for j in range(0, 9, 3):
            print(*state[j:j+3])
        print("g =", g, "h =", h, "f =", f)
    print("\nTotal moves =", len(path) - 1)
    
print("Enter Initial State:")
start = list(map(int, input().split()))
print("Enter Goal State:")
goal = list(map(int, input().split()))

print("\n===== MISPLACED TILES =====")
path = astar(start, goal, misplaced)
if path:
    display(path, goal, misplaced)
else:
    print("No solution")

print("\n===== MANHATTAN DISTANCE =====")
path = astar(start, goal, manhattan)
if path:
    display(path, goal, manhattan)
else:
    print("No solution")

