# Matrix Tetris

## Overview
Matrix Tetris is a local desktop Tetris game built with Python and Pygame. It uses a terminal-inspired green-on-black visual style with outline blocks, scanlines, and a compact next-piece preview.

The project solves a simple but complete gameplay problem: provide a clean, lightweight, immediately playable Tetris experience that runs locally without any backend, cloud service, or external data.

## Features
- Classic Tetris gameplay with falling blocks, line clears, and score tracking
- Matrix-style visual theme with green outlines and scanline effects
- Next-piece preview panel
- Ghost-piece preview to show the landing position
- Pause and restart controls
- Fast local startup through a single entry point

## Architecture / How It Works
The project is intentionally small and self-contained.

- `main.py` starts the application and opens the main menu.
- `game.py` contains the gameplay loop, rendering, piece logic, collision checks, line clearing, and input handling.
- `constants.py` stores board size, screen size, color values, and movement tuning.

The runtime flow is:
1. Launch the menu from `main.py`
2. Start a game on any key press
3. Use keyboard input to move, rotate, and drop pieces
4. Clear lines to increase the score
5. Restart after game over with `Esc`

## Tech Stack
- Python
- Pygame
- Standard library modules: `random`, `sys`, `time`

## Performance & Metrics
- Target update rate: `60 FPS` gameplay loop `(approx)`
- Board size: `10 x 20`
- Soft drop speed: `6x` faster than normal fall speed `(configurable)`
- Input repeat timing: `150 ms` initial delay, `60 ms` repeat interval `(approx)`
- Formal benchmark data: not collected

## Getting Started

### Prerequisites
- Python 3
- `pip`
- `pygame` installed from `requirements.txt`

### Installation
```bash
pip install -r requirements.txt
```

### Run the Project
```bash
python main.py
```

## Deployment
This project is designed for local desktop use only.

- Local: run `python main.py`
- Cloud: not applicable for this version

## Project Structure
- `main.py` - application entry point
- `game.py` - game loop, rendering, and gameplay logic
- `constants.py` - screen, board, and tuning constants
- `requirements.txt` - dependency list
- `.gitignore` - ignored files and local environment artifacts

## Use Cases
- Portfolio project for Python and Pygame
- Beginner-friendly game programming example
- Local demo for reviewing game loop and collision logic

## Future Improvements
- Add a proper score high-score system
- Add sound effects and background music
- Add a start screen with instructions
- Add difficulty progression and level scaling
- Split rendering and game logic into separate modules

## Contributing
Contributions are welcome if you want to improve gameplay, visuals, or structure. Keep changes focused and avoid breaking the current local play flow.

## License
No license has been added yet.
