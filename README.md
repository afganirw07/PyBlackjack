# Python Casino

This project is a simple command-line Blackjack (21) game written in Python.

## How to Play

The objective of the game is to get a card total closer to 21 than the dealer, without exceeding it.

1.  You start with a wallet of $100.
2.  Each round costs $10 to play.
3.  You and the dealer are each dealt two cards. One of the dealer's cards is shown.
4.  You can choose to **Hit** (take another card) or **Stand** (keep your current hand).
5.  If your card total exceeds 21, you **Bust** and lose the bet.
6.  The dealer will continue to take cards until their total is 17 or more.
7.  The winner is determined as follows:
    *   If your card total is greater than the dealer's total (and not over 21), you win.
    *   If the dealer's total exceeds 21, you win.
    *   If your card total is the same as the dealer's, the result is a **Push** (a tie).
    *   If the dealer's card total is greater than yours, you lose.

## How to Run the Project

1.  Make sure you have Python installed on your system.
2.  Open your terminal or command prompt.
3.  Navigate to the directory where the `main.py` file is located.
4.  Run the following command:

    ```bash
    python main.py
    ```

## Controls

-   Use the numbers `1` and `2` to select options in the menu.
-   Press `Enter` to continue after each round.
