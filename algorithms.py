'''
This file will contain implementations of each algorithm/agent type.
'''
import random

# class RandomAgent:
#   def __str__(self):
#     return "Random Agent"
#   def getMove(self, problem):
#     moves = problem.getLegalMoves()
#     return moves[random.randrange(len(moves))]

class RandomAgent:
    def choose_move(self, game):
        # Pick a random move from the moves the game allows.
        return random.choice(game.getLegalMoves())


class BaseQLearningAgent:
    def __init__(self, epsilon, alpha, gamma):
        self.epsilon = epsilon
        self.alpha = alpha
        self.gamma = gamma

    def choose_move(self, game):
        legal_moves = game.getLegalMoves()
        if not legal_moves:
            raise RuntimeError("No legal moves are available.")

        # Explore sometimes. Otherwise, choose a move with the best score.
        if random.random() < self.epsilon:
            return random.choice(legal_moves)

        state = game.get_state()
        scores = {
            move: self.get_q_value(state, move) for move in legal_moves
        }
        best_score = max(scores.values())
        best_moves = [move for move, score in scores.items() if score == best_score]
        return random.choice(best_moves)

    def update_q_value(
        self, state, move, reward, next_state, done, next_legal_moves
    ):
        # Count future rewards only if the game is still running.
        target = reward
        if not done:
            best_next_value = max(
                (
                    self.get_q_value(next_state, next_move)
                    for next_move in next_legal_moves
                ),
                default=0.0,
            )
            target += self.gamma * best_next_value

        old_value = self.get_q_value(state, move)
        change = self.alpha * (target - old_value)
        self.apply_update(state, move, change)


class QLearningAgent(BaseQLearningAgent):
    def __init__(self, epsilon=0.1, alpha=0.1, gamma=0.9):
        super().__init__(epsilon, alpha, gamma)
        self.q_values = {}

    def get_q_value(self, state, move):
        return self.q_values.get((state, move), 0.0)

    def apply_update(self, state, move, change):
        self.q_values[(state, move)] = self.get_q_value(state, move) + change


class ApproximateQLearningAgent(BaseQLearningAgent):
    def __init__(self, feature_function, epsilon=0.1, alpha=0.01, gamma=0.9):
        super().__init__(epsilon, alpha, gamma)
        self.feature_function = feature_function
        self.weights = {}

    def get_q_value(self, state, move):
        # Score a move by multiplying each feature by its learned weight.
        features = self.feature_function(state, move)
        return sum(
            self.weights.get(name, 0.0) * value
            for name, value in features.items()
        )

    def apply_update(self, state, move, change):
        # Update each weight according to how much its feature contributed.
        for name, value in self.feature_function(state, move).items():
            old_weight = self.weights.get(name, 0.0)
            self.weights[name] = old_weight + change * value


def treasure_hunt_features(game, state, move):
    directions = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1),
    }

    # Find the square where the agent would land without moving it.
    row, column = state
    row_change, column_change = directions[move]
    next_row = row + row_change
    next_column = column + column_change
    next_position = (next_row, next_column)

    # Scale distance to the treasure to a value between 0 and 1.
    treasure_row, treasure_column = game.treasure_position
    distance = abs(next_row - treasure_row) + abs(next_column - treasure_column)
    max_distance = max(1, 2 * (game.board_size - 1))
    reaches_treasure = next_position == game.treasure_position

    return {
        "bias": 1.0,
        "distance_to_treasure": distance / max_distance,
        "reaches_treasure": float(reaches_treasure),
        "enters_hazard": float(
            next_position in game.harmful_spaces and not reaches_treasure
        ),
    }
#References:
#youtube video - 