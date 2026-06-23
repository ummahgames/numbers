# Number Guessing Game

A fun web-based number guessing game that uses speech recognition! Say numbers between 1 and 100 to guess the correct number and earn points. Features include:

- Speech recognition for hands-free gameplay
- Beautiful animations and visual feedback
- Confetti celebration for correct guesses
- Score tracking
- Modern, responsive UI

## Setup

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Flask application:
```bash
python app.py
```

3. Open your web browser and navigate to `http://localhost:5000`

## How to Play

1. Click the "New Number" button to start a new game
2. Click "Start Speaking" when you're ready to make a guess
3. Say a number between 1 and 100
4. Get visual feedback on whether your guess was correct
5. Earn 10 points for each correct guess!

## Requirements

- Python 3.6 or higher
- Modern web browser with speech recognition support (Chrome recommended)
- Internet connection (for loading UI dependencies)

## Technical Details

The game uses:
- Flask for the backend
- Web Speech API for speech recognition
- TailwindCSS for styling
- Canvas Confetti for celebration effects 