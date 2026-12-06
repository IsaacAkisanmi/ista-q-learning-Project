# import problems as prb
# import algorithms as alg

# '''
# This file will contain the code needed to run a demonstration of your project. 

# For the progress report, it should contain code that shows a brief demonstration of random agents attempting to solve each problem. 

# For the final report, it should contain code that shows a brief demonstration of each algorithm attempting to solve each problem. 

# In both cases, to make sure we can grade these all in time, please ensure that each demonstration is just long enough to show some
# meaningful behavior. If your problem is chess playing, for example, you might show 5 moves from each player, where one player uses one 
# algorithm and one player uses another. If your problem is snake, you might show game long enough for the player to eat two apples or die
# (whichever comes first).
# '''

# demoGame = prb.Game(prb.TicTacToe(),alg.RandomAgent(),alg.RandomAgent())
# demoGame.playGame()

import random
from functools import partial

import cv2

from algorithms import (
    ApproximateQLearningAgent,
    QLearningAgent,
    RandomAgent,
    snake_features,
    treasure_hunt_features,
)
from comparisons import train_agent
from problems import SnakeGame, TreasureHunt


def show_board(game, title):
    # Get the board colors and make each square bigger.
    board = game.display(as_grid=True)
    image = cv2.resize(
        board, None, fx=80, fy=80, interpolation=cv2.INTER_NEAREST
    )

    # Add space above the board for the game and agent names.
    image = cv2.copyMakeBorder(
        image, 36, 0, 0, 0, cv2.BORDER_CONSTANT, value=(30, 30, 30)
    )
    cv2.putText(
        image, title, (10, 24), cv2.FONT_HERSHEY_SIMPLEX,
        0.55, (255, 255, 255), 1, cv2.LINE_AA
    )

    # Pause briefly so each move is easy to see.
    cv2.imshow("Game", image)
    cv2.waitKey(150)


def run_demo(game, agent, title, food_limit=None):
    # Show the starting board before the agent makes a move.
    game.reset()
    print(f"\n{title}")
    show_board(game, title)

    # Let the agent take one turn at a time and show the new board.
    while not game.game_over:
        move = agent.choose_move(game)
        game.take_action(move)
        show_board(game, title)

        # End the Snake demo once it reaches the food limit.
        if food_limit is not None and game.score >= food_limit:
            break

    reason = game.end_reason
    if not reason:
        reason = "Demo food limit reached."

    print(f"Reason: {reason}")
    if food_limit is not None:
        print(f"Food collected: {game.score}")
    print(f"Total moves: {game.moves}")
    print(f"Total reward: {game.total_reward}")

    # Leave the final board on screen before starting the next run.
    cv2.waitKey(750)


def run_game_demos(game_name, game, feature_function, food_limit=None):
    random_agent = RandomAgent()
    tabular_agent = QLearningAgent()

    # Give the approximate agent the features for this game.
    game_features = partial(feature_function, game)
    approximate_agent = ApproximateQLearningAgent(game_features)

    # Train both learning agents for the same number of games.
    for agent in (tabular_agent, approximate_agent):
        random.seed(450)
        train_agent(game, agent, episodes=1_000)

        # Turn off random exploration so the agent uses what it learned.
        agent.epsilon = 0

    agents = [
        ("Random Agent", random_agent),
        ("Tabular Q-learning", tabular_agent),
        ("Approximate Q-learning", approximate_agent),
    ]

    for agent_name, agent in agents:
        random.seed(451)
        title = game_name + " | " + agent_name
        run_demo(game, agent, title, food_limit)


if __name__ == "__main__":
    try:
        # Show each agent playing Treasure Hunt first, then Snake.
        run_game_demos("Treasure Hunt", TreasureHunt(), treasure_hunt_features)
        run_game_demos("Snake", SnakeGame(), snake_features, food_limit=2)
    finally:
        # Close the game window when the demo finishes.
        cv2.destroyAllWindows()