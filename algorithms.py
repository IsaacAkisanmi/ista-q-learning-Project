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



#References:
#youtube video - 