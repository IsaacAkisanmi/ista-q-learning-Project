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

class RandomAgent:  #define a class for agent
    def choose_move(self, game):
        legal_moves = game.getLegalMoves() #ask for all legal moves from the game
        return random.choice(legal_moves) #return a random action from the list

class QLearningAgent:
    def __init__(self, epsilon=0.1, alpha=0.1, gamma=0.9):
        self.epsilon = epsilon
        self.alpha = alpha  # How much each update changes the old value
        self.gamma = gamma  # How much future rewards count
        self.q_values = {}

    def choose_move(self, game):
        legal_moves = game.getLegalMoves()
        if not legal_moves:
            raise RuntimeError("No legal moves are available.")

    
        # Explore by choosing a random legal move.
        if random.random() < self.epsilon:
            return random.choice(legal_moves)

        # Look up each legal move's score in the current state.
        state = game.get_state()
        move_scores = {
            move: self.q_values.get((state, move), 0.0)
            for move in legal_moves
        }

        # Choose randomly if several moves share the highest score.
        best_score = max(move_scores.values())
        best_moves = [
            move for move, score in move_scores.items()
            if score == best_score
        ]
        return random.choice(best_moves)

    def update_q_value(
        self, state, move, reward, next_state, done, next_legal_moves
    ):
        key = (state, move)
        old_value = self.q_values.get(key, 0.0)

        # Start with the immediate reward.
        target = reward

        # Include the best legal next move's value if the game continues.
        if not done:
            best_next_value = max(
                (
                    self.q_values.get((next_state, next_move), 0.0)
                    for next_move in next_legal_moves
                ),
                default=0.0
            )
            target += self.gamma * best_next_value

        self.q_values[key] = old_value + self.alpha * (target - old_value)

def treasure_hunt_features(game, state, move):
    directions = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1)
    }

    # Find where the agent would land after this move.
    row, column = state
    row_change, column_change = directions[move]
    next_row = row + row_change
    next_column = column + column_change
    next_position = (next_row, next_column)

    # Scale the distance to the treasure to a value between 0 and 1.
    treasure_row, treasure_column = game.treasure_position
    distance = abs(next_row - treasure_row) + abs(next_column - treasure_column)
    max_distance = max(1, 2 * (game.board_size - 1))
    reaches_treasure = next_position == game.treasure_position

    # Describe the move without playing it.
    return {
        "bias": 1.0,
        "distance_to_treasure": distance / max_distance,
        "reaches_treasure": float(reaches_treasure),
        "enters_hazard": float(
            next_position in game.harmful_spaces and not reaches_treasure
        )
    }

#References:
#youtube video - 