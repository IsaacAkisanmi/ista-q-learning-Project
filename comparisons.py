'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''
import random
from functools import partial

from algorithms import QLearningAgent, ApproximateQLearningAgent, RandomAgent, treasure_hunt_features
from problems import TreasureHunt


def train_agent(game, agent, episodes):
    for _ in range(episodes):
        state = game.reset()

        while not game.game_over:
            move = agent.choose_move(game)
            next_state, reward, done = game.take_action(move)
            next_legal_moves = [] if done else game.getLegalMoves()
            #let the agent learn from the move and its reward
            agent.update_q_value(
                state, move, reward, next_state, done, next_legal_moves
            )
            state = next_state

def evaluate_agent(game, agent, episodes):
    if episodes < 1:
        raise ValueError("Use at least one evaluation episode.")

    treasures_found = 0
    total_reward = 0

    for _ in range(episodes):
        game.reset()

        # Let the agent play without updating what it learned.
        while not game.game_over:
            move = agent.choose_move(game)
            game.take_action(move)

        if game.end_reason == "Treasure found":
            treasures_found += 1

        total_reward += game.total_reward

    average_reward = total_reward / episodes
    return treasures_found, average_reward


if __name__ == "__main__":
    game = TreasureHunt()
    tabular_agent = QLearningAgent()
    approximate_agent = ApproximateQLearningAgent(
        partial(treasure_hunt_features, game)
    )

    # Give both learning agents the same number of training episodes.
    for agent in (tabular_agent, approximate_agent):
        random.seed(450)
        train_agent(game, agent, episodes=1_000)
        agent.epsilon = 0  # Turn off exploration for evaluation.

    evaluation_episodes = 100
    agents = [
        ("Tabular Q-learning", tabular_agent),
        ("Approximate Q-learning", approximate_agent),
        ("Random agent", RandomAgent()),
    ]
    
    for label, agent in agents:    
        random.seed(451)
        found, average_reward = evaluate_agent(game, agent, evaluation_episodes)
        print(
            f"{label}: {found}/{evaluation_episodes} treasures found, "
            f"average reward {average_reward:.2f}"
        )