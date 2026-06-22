# Quantum Guess — Sci-Fi Number Guessing Game 🎮

Quantum Guess is a premium, cyber-themed number guessing game containing a high-fidelity **Web User Interface** with rich audio synthesis, responsive animations, and physical confetti triggers, alongside a lightweight, interactive **Python CLI** console game.

![Quantum Guess Preview](assets/quantumguess-preview.png)

## 🌌 Key Features

### ⚡ Cyberpunk Web UI (`index.html`)
- **Aesthetic Visuals:** Futuristic neon dark-theme dashboard with custom Outfit typography, dynamic radial background glows, and glowing card borders.
- **Audio Synthesizer:** Real-time sound effects generated programmatically via the **Web Audio API** (using frequency-sweeping oscillator nodes):
  - *Click sound:* 600Hz Sine wave snap.
  - *Hint sound:* 440Hz to 880Hz Triangle wave frequency sweep.
  - *Failure sound:* 220Hz to 110Hz Sawtooth wave dive.
  - *Success sound:* Programmatic arpeggio chord progression (C5 -> E5 -> G5 -> C6).
- **Proximity Thermometer:** Interactive progress bar that tracks how close you are to the secret frequency, changing colors dynamically (Cold Blue -> Warm Amber -> Hot Coral Red).
- **Difficulty Modes:** Play across three modes with customized number ranges and attempt limits:
  - **Easy:** Range `1 - 50` (10 attempts allowed).
  - **Medium:** Range `1 - 100` (7 attempts allowed).
  - **Hard:** Range `1 - 500` (5 attempts allowed).
- **Session Stats:** Tracks your **Guesses Left** and stores your **Best Score** for each difficulty during the active session.
- **Confetti Celebration:** Canvas-based interactive falling confetti physics system that triggers upon winning the game.

### 🐍 CLI Console Game (`maingame.py`)
- **Standard Loop:** A clean, infinite-loop number-guessing console script.
- **Feedback & Validation:** Tells you if your guess is too high or too low, and catches any non-integer input errors gracefully.

---

## 🛠️ Technology Stack

- **Web Version:** HTML5, Vanilla CSS3 (Custom Properties, Keyframe Animations), JavaScript ES6, Web Audio API, HTML5 Canvas.
- **CLI Version:** Python 3 (built-in `random` module).

---

## 🚀 How to Play

### Running the Web Game
1. Simply double-click `index.html` in your browser.
2. Select your difficulty level (Easy, Medium, Hard).
3. Input your guess in the console terminal card and click **GUESS** or press **Enter**.
4. Read the Frequency Log badges (Red with down arrow for "too high", Blue with up arrow for "too low") to adapt your next guess.
5. Hit the jackpot to trigger the success arpeggio and confetti! Click **PLAY AGAIN** to reset the quantum state.
6. Toggle sound on/off using the speaker button in the top-right corner.

### Running the Python CLI version
Ensure you have Python 3 installed. Run the command-line game from your terminal:

```bash
python maingame.py
```

Input numbers between 1 and 100 as prompted.

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
