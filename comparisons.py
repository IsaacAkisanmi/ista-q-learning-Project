'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''
import random

from algorithms import QLearningAgent
from problems import TreasureHunt


def train_agent(game, agent, episodes):
    for _ in range(episodes):
        state = game.reset()

        while not game.game_over:
            move = agent.choose_move(game)
            next_state, reward, done = game.take_action(move)
            next_legal_moves = [] if done else game.getLegalMoves()

            agent.update_q_value(
                state, move, reward, next_state, done, next_legal_moves
            )
            state = next_state


if __name__ == "__main__":
    random.seed(450)
    game = TreasureHunt()
    agent = QLearningAgent()

    train_agent(game, agent, episodes=1_000)
    print(f"Q-table entries after training: {len(agent.q_values)}")
  
