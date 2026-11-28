class Puzzle:

    def __init__(self, start, goal):
        self.start = start
        self.goal = goal

    def heuristic(self, state):

        count = 0

        for i in range(9):

            if state[i] != 0 and state[i] != self.goal[i]:
                count += 1

        return count

    def get_neighbors(self, state):

        neighbors = []

        zero = state.index(0)

        moves = [-3, 3, -1, 1]

        for move in moves:

            new_pos = zero + move

            if new_pos < 0 or new_pos >= 9:
                continue

            if move == -1 and zero % 3 == 0:
                continue

            if move == 1 and zero % 3 == 2:
                continue

            new_state = list(state)

            new_state[zero], new_state[new_pos] = new_state[new_pos], new_state[zero]

            neighbors.append(tuple(new_state))

        return neighbors

    def search(self):

        open_list = [self.start]
        close_list = []

        g = {self.start: 0}
        parent = {self.start: None}

        while open_list:

            current = open_list[0]

            for state in open_list:

                if g[state] + self.heuristic(state) < g[current] + self.heuristic(current):
                    current = state

            open_list.remove(current)

            if current == self.goal:

                path = []

                while current is not None:
                    path.append(current)
                    current = parent[current]

                path.reverse()

                print("Solution Found!")

                for state in path:

                    for i in range(0, 9, 3):
                        print(state[i:i+3])

                    print()

                print("Total Moves:", len(path) - 1)

                return

            for neighbor in self.get_neighbors(current):

                new_cost = g[current] + 1

                if neighbor not in g or new_cost < g[neighbor]:

                    g[neighbor] = new_cost
                    parent[neighbor] = current

                    if neighbor in close_list:
                        close_list.remove(neighbor)

                    if neighbor not in open_list:
                        open_list.append(neighbor)

            close_list.append(current)

        print("No Solution Found!")


start = (
    1, 2, 3,
    5, 6, 0,
    7, 8, 4
)

goal = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)

obj = Puzzle(start, goal)

obj.search()