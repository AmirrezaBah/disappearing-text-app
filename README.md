# Disappearing Text App

A Python desktop writing challenge built with Tkinter. The application encourages continuous writing through a countdown timer, keyboard-driven timer resets, and a save-or-discard workflow. It demonstrates event-driven graphical programming, scheduled callbacks, file handling, and application state management.

## Features

- Text editor with four configurable initial countdown durations.
- Keyboard-triggered and manual timer reset controls.
- Plain-text export using a graphical file-save dialog.
- Save prompt when the countdown expires.
- Built-in instructions and randomly selected motivational quotes from a bundled text file.

## Requirements

- Python 3 (Python 3.11 or 3.12 recommended).
- Tkinter and a graphical desktop environment.
- No third-party Python packages are required; all imports are from the standard library.

Tkinter is normally included with the official Python installer for Windows and macOS. On Debian or Ubuntu, install it if necessary:

```bash
sudo apt install python3-tk
```

Check whether Tkinter is available:

```bash
python -m tkinter
```

This should open a small demonstration window. On systems where Python 3 is invoked as `python3`, substitute that command throughout.

## Getting started

```bash
git clone https://github.com/AmirrezaBah/disappearing-text-app.git
cd disappearing-text-app
python main.py
```

Launch the application from the repository root so it can locate `motivational_quotes.txt`. There is no pip installation step.

## Usage

1. Select a difficulty level.
2. Click **Start** to clear the placeholder and begin a writing session.
3. Continue typing or use **Reset Timer** during the session to reset the countdown (see the known limitation below).
4. Click **Save** to stop the session and export your writing to a text file.
5. When the countdown expires, the application opens a save dialog. If you cancel, you can choose whether to discard the text or keep it in the editor.

Use **Instructions** to view the in-app guide and **Motivational Quote** to display a random quote.

### Difficulty settings

| Difficulty | Initial duration |
| --- | ---: |
| Easy | 6 minutes |
| Medium | 3 minutes |
| Hard | 1 minute |
| Insane | 20 seconds |

**Important:** Starting another session clears the editor. There is no automatic backup or recovery mechanism. Save important writing before beginning another session or closing the application.

## Project structure

| File | Responsibility |
| --- | --- |
| `main.py` | Tkinter interface, event bindings, countdown scheduling, session state, and text export |
| `motivational_quotes.txt` | Bundled quotes used by the motivational quote feature |
| `.gitignore` | Excludes generated Python files, local environments, and IDE settings |

## Implementation notes

The interface is built with Tkinter widgets and the grid layout manager. The countdown is scheduled through `root.after()` and canceled through `root.after_cancel()`. Button commands and a root-level keyboard binding invoke callbacks, while module-level variables track the selected difficulty, countdown, and pending callback identifier. Export uses Tkinter's file dialog and Python's built-in file operations.

## Known limitations

- Timer resets currently pass the stored difficulty name to a function that expects a single-letter code. As a result, resets fall through to the 20-second setting even when a longer duration was selected.
- The root-level keyboard binding and manual reset button can invoke the reset function before a countdown is scheduled, potentially raising a Tkinter callback error. Select a difficulty and start the session before typing or using Reset Timer.
- The countdown decrements immediately on starting or resetting, rather than waiting one second before the first decrement.
- There is no autosave, undo-based recovery, or persistent session state. The save operation uses the platform's default text encoding.
- The interface specifies the Kristen ITC font; appearance may vary on systems where it is unavailable.

These limitations are retained from the original implementation. The project is a small educational desktop application rather than a production writing tool.

## Author

Amirreza Bahmani
