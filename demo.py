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

import cv2

from problems import TreasureHunt, SnakeGame
from algorithms import RandomAgent


def show_board(game):
    grid = game.display(as_grid=True)
    frame = cv2.resize(
        grid, None, fx=80, fy=80, interpolation=cv2.INTER_NEAREST
    )
    cv2.imshow("Game", frame)
    cv2.waitKey(150)


def run_demo():
    game = TreasureHunt()
    agent = RandomAgent()

    print("TREASURE HUNT")
    show_board(game)

    while not game.game_over:
        action = agent.choose_move(game)
        game.take_action(action)
        show_board(game)

    print("Game finished.")
    print(f"Reason: {game.end_reason}")
    print(f"Total moves: {game.moves}")
    print(f"Total reward: {game.total_reward}")


def run_snake_demo():
    game = SnakeGame(board_size=4, max_moves=30)
    agent = RandomAgent()

    print("\nSNAKE GAME")
    show_board(game)

    while not game.game_over:
        action = agent.choose_move(game)
        game.take_action(action)
        show_board(game)

    print("Snake game finished.")
    print(f"Reason: {game.end_reason}")
    print(f"Total moves: {game.moves}")
    print(f"Food collected: {game.score}")
    print(f"Total reward: {game.total_reward}")


if __name__ == "__main__":
    try:
        run_demo()
        cv2.waitKey(750)
        run_snake_demo()
        cv2.waitKey(750)
    finally:
        cv2.destroyAllWindows()