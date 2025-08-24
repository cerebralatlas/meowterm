# 🐱 MeowTerm - Interactive Terminal Cats

A delightful terminal-based virtual cat simulator where ASCII cats roam your command line! Watch your adorable pets move around, take care of them, and enjoy their company right in your terminal.

## ✨ Features

- **Animated ASCII Cats**: Watch cute cats move back and forth across your terminal
- **Personality System**: Each cat has unique personality traits (Lazy 😴, Active ⚡, Curious 🔍, Friendly 😊, Grumpy 😾)
- **Individual Cat Interactions**: Select and interact with specific cats using `select <number> <action>`
- **Deep Care System**: Monitor hunger, happiness, health, energy, level, and experience
- **Random Events**: Cats find toys, get sick, level up, and experience mood changes
- **Multi-Cat Support**: Add multiple cats to create your own diverse terminal cat colony
- **Persistent State**: All cat data automatically saved and restored between sessions
- **Real-time Animation**: Personality-based movement speeds and smooth multi-threaded animation
- **Dynamic Expressions**: Cats show emotions based on their current state and health
- **Statistics Tracking**: View detailed colony stats and personality distribution

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- Terminal with ASCII support

### Installation

1. Clone or download this repository:

```bash
git clone <your-repo-url>
cd meowterm
```

2. Run the game:

```bash
python3 main.py
```

## 🎮 How to Play

Once you start the game, you'll see your cats moving around the terminal. Each cat displays:

- **Name**: The cat's identifier
- **Hunger Level**: 0-100 (lower is better fed)
- **Happiness Level**: 0-100 (higher is happier)
- **Sleep Status**: Whether the cat is currently sleeping

### Available Commands

| Command | Description |
|---------|-------------|
| `feed` | Feed all cats (reduces hunger, increases happiness) |
| `play` | Play with all cats (increases happiness, slightly increases hunger) |
| `sleep` | Let all cats sleep (temporarily stops movement, reduces hunger, increases happiness) |
| `pet` | Pet all cats (increases happiness) |
| `add-cat` | Add a new cat to your terminal |
| `remove-cat` | Remove a cat from your terminal |
| `show` | Display current cats (happens automatically) |
| `help` | Show the help menu |
| `exit` | Exit the game and save state |

## 🐾 Cat Care Tips

- **Feeding**: Keep hunger levels low by feeding regularly
- **Playing**: Increase happiness through play sessions
- **Petting**: A quick way to boost happiness
- **Sleep**: Let cats rest to restore their energy and mood
- **Balance**: Playing increases hunger, so remember to feed after playtime!

## 💾 Save System

Your cats' states are automatically saved to `cat_state_ultimate.json` when you exit the game. This includes:

- Cat names and positions
- Hunger and happiness levels
- Movement direction
- All custom cats you've added

## 🛠️ Technical Details

- **Language**: Python 3
- **Dependencies**: Standard library only (os, time, random, json, threading)
- **Animation Rate**: 0.3 seconds refresh rate
- **Terminal Width**: Optimized for 60-character width
- **Multi-threading**: Separate thread for smooth cat movement

## 🎨 ASCII Art

Each cat is represented by this adorable ASCII art:

```
 /\_/\
( o.o )
 > ^ <
```

With randomized facial expressions including:

- `o.o` (normal)
- `^.^` (happy)
- `>.<` (playful)

## 🐛 Troubleshooting

**Cats not moving smoothly?**

- Ensure your terminal supports ASCII characters
- Try adjusting your terminal size

**State not saving?**

- Check write permissions in the current directory
- Ensure you exit with the `exit` command, not Ctrl+C

**Performance issues?**

- Close other terminal applications
- Ensure Python 3.6+ is being used

## 🤝 Contributing

Feel free to contribute to MeowTerm! Some ideas for improvements:

- Additional cat breeds with different ASCII art
- More interactive commands
- Color support for terminals that support it
- Sound effects (terminal bell)
- Cat personality traits

## 📝 License

This project is open source. Feel free to modify and share!

## 🎉 Enjoy Your Terminal Cats

Have fun taking care of your digital feline friends! Remember to check on them regularly - happy cats make for a happy terminal experience! 🐱✨

---
*Made with ❤️ for cat lovers and terminal enthusiasts*
