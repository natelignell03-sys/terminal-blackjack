Terminal Blackjack 🃏

Project Overview
Terminal Blackjack is a Python-based Blackjack game that allows users to play against a computer-controlled dealer directly in the terminal. The original project uses object-oriented programming with separate classes for cards, decks, players, and dealers.

For my BAN 701 GitHub Repository Improvement Project, I selected this existing open-source repository and implemented three improvements to make the game more reliable, interactive, and user-friendly.

Original Repository: https://github.com/Harkin-13/terminal-blackjack

My Improved Repository: https://github.com/natelignell03-sys/terminal-blackjack

Original Game Features
Object-oriented design using Card, Deck, Player, and Dealer classes.
Blackjack scoring with Aces counting as 1 or 11.
Automatic dealer decisions based on Blackjack rules.
Detection of Blackjack wins, losses, and ties.
Terminal-based gameplay.
Ability to play multiple rounds.

Improvements Made

Improvement 1: Input Validation

I added input validation to prevent the game from accepting incorrect player choices.
Players must enter either hit or stand. If an invalid response is entered, the game displays an error message and asks the player to try again.
This improvement prevents unexpected behavior and makes the game easier to use.

Improvement 2: Win/Loss/Tie Tracking

I added a scoreboard that tracks the player's results across multiple rounds.
The game now records:

Total wins
Total losses
Total ties

The scoreboard appears after each completed round and updates based on the outcome. The totals remain available throughout the current game session.
This improvement allows players to monitor their performance over time.

Improvement 3: Improved Game Instructions and User Experience

I improved the game's instructions and terminal presentation to make Blackjack easier for beginners.

Changes include:
A welcome message when the game starts.
Instructions explaining the objective of Blackjack.
Explanations of card values and basic rules.
Instructions explaining the hit and stand commands.
Clear headings separating individual rounds.
These improvements make the game easier to understand and navigate.

How to Run the Game

Requirements:
Python 3.10 or newer.
No external libraries required.

Instructions:
Download or clone this GitHub repository.
Open the project folder in Visual Studio Code or another Python-compatible environment.
Open a terminal in the project folder.

Run the following command:
python blackjack.py
Follow the instructions displayed in the terminal to begin playing.

Testing
I manually tested the game after implementing each improvement.

Input Validation Testing:
Entered valid commands such as hit and stand.
Entered invalid commands to confirm the game requests another response.
Verified that gameplay continues normally after valid input.

Win/Loss/Tie Tracking Testing:
Played multiple rounds of Blackjack.
Verified that wins, losses, and ties update the scoreboard.
Confirmed that the scoreboard retains results between rounds.

Game Instructions and User Experience Testing:
Ran the game to verify that the welcome message appears.
Confirmed that the game instructions are displayed before gameplay.
Verified that the new round headings appear during gameplay.
Confirmed that the game still runs correctly after the changes.

Known Limitations
The game runs entirely in the terminal and does not have a graphical interface.
The scoreboard resets when the program is closed.
The game does not include a betting or chip-management system.

Development Process
Each improvement was developed using a separate Git branch.
The changes were committed and pushed to GitHub, then merged into the main branch through pull requests.
Git and GitHub were used to manage the development process and document the improvements.

AI Assistance
I used ChatGPT as a development assistant during this project.

AI assistance included:
Gave ideas for making improvements
Help explain Python code and what things mean
Helped create the pull requests

I tested the improvements by running the Blackjack game and checking that the new features worked as expected.

Conclusion
This project improved an existing Python Blackjack game by adding input validation, tracking player results, and providing clearer instructions.
Through this project, I gained experience working with an existing codebase, debugging Python programs, testing changes, and using GitHub for version control and collaboration.