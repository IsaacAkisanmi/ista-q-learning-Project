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

def evaluate_snake_agent(game, agent, episodes, seed):
    if episodes < 1:
        raise ValueError("Use at least one evaluation episode.")

    total_food = 0
    total_reward = 0

    for episode in range(episodes):
        # Reset the game so each agent starts this episode with food
        # in the same square.
        random.seed(seed + episode)
        game.reset()

        # Let the agent finish the game without updating what it learned.
        while not game.game_over:
            move = agent.choose_move(game)
            game.take_action(move)

        # The score tells us how many pieces of food the snake ate.
        total_food += game.score
        total_reward += game.total_reward

    # Calculate the average food and reward per game.
    return total_food / episodes, total_reward / episodes


def compare_snake(board_size, seed):
    # Give all three agents the same board size and move limit.
    game = SnakeGame(board_size=board_size, max_moves=30)
    tabular_agent = QLearningAgent()

    # Give the approximate agent access to features from this Snake board.
    approximate_agent = ApproximateQLearningAgent(partial(snake_features, game))

    # Give both learning agents the same number of practice games.
    for agent in (tabular_agent, approximate_agent):
        random.seed(seed)
        train_agent(game, agent, episodes=1_000)

        # Turn off exploration so the agent uses what it learned.
        agent.epsilon = 0

    print(f"\nSnake {board_size}x{board_size} | seed {seed}")

    # Include the random agent as a baseline for the comparison.
    agents = [
        ("Tabular Q-learning", tabular_agent),
        ("Approximate Q-learning", approximate_agent),
        ("Random agent", RandomAgent()),
    ]

    # Test all three agents for 100 games using a separate evaluation seed.
    for label, agent in agents:
        average_food, average_reward = evaluate_snake_agent(
            game, agent, episodes=100, seed=seed * 1_000
        )
        print(
            f"{label}: average food {average_food:.2f}, "
            f"average reward {average_reward:.2f}"
        )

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

      # Repeat the Snake comparison on both board sizes with three seeds.
    for board_size in (4, 6):
        for seed in (450, 451, 452):
            compare_snake(board_size, seed)