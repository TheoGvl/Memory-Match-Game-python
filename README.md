CLASSIC MEMORY MATCH GAME
=========================

A fully interactive, grid-based memory puzzle game built with Python and the Flet UI framework. This project demonstrates state management, asynchronous event handling, and dynamic UI manipulation using modern Flet standards.

FEATURES
--------
* 4x4 Grid Layout: A clean, responsive game board containing 16 interactive cards.
* Randomized Game Board: Uses Python's built-in 'random' library to perfectly shuffle 8 pairs of icons every time a new game starts.
* Asynchronous Logic: Utilizes 'asyncio.sleep()' to pause the game briefly when two non-matching cards are flipped, giving the player time to memorize their positions before flipping them back over.
* UI Locking (Anti-Spam): Implements a boolean state flag ('is_animating') to temporarily disable user input while the game evaluates a matched pair, preventing bugs caused by rapid clicking.
* Modern Flet Compliance: Fully updated to utilize Flet's latest component architecture, strictly separating the backend game state from the frontend UI for maximum stability.

TECH STACK & REQUIREMENTS
-------------------------
* Language: Python 3.8+
* Framework: Flet (v0.80.0+)
* Key Concepts: State Management, Asynchronous Programming, GUI Grids

INSTALLATION
------------
1. Clone or download this repository.
2. Install the required Flet dependency via pip:
   pip install flet

HOW TO RUN
----------
1. Launch the app:
   python memory.py

HOW TO PLAY
-----------
1. Click any card on the grid to reveal its hidden icon.
2. Click a second card to try and find its exact match. 
   - If the icons match, the cards will turn green and stay face-up.
   - If they do not match, the game will pause for 1 second so you can memorize their positions before they automatically flip back face-down.
3. Match all 8 pairs to win the game! 
4. Once you win, click the "Play Again" button to instantly shuffle the deck and start a new round.
