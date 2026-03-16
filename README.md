# 🧬 Animal Cell Simulator

An interactive, animated animal cell simulation built with **Pygame**. Explore organelles, read their functions, and watch the cell divide — all in real time.

---

## Features

- **Animated cell** with a pulsing membrane and cytoplasm texture
- **9 organelles** rendered with detailed shapes and motion:
  - Mitochondria (with cristae)
  - Golgi Apparatus (with budding vesicles)
  - Lysosome × 2
  - Rough ER + Smooth ER
  - Ribosome × 2
  - Centrosome
  - Vacuole
- **Nucleus** with nucleolus, chromatin, and double membrane
- **Click any organelle or the nucleus** to see its name and description
- **Cell division animation** triggered by a keypress — stretching, pinching, and splitting into two daughter cells
- Hexagonal background grid for a stylized look

---

## Requirements

- Python 3.x
- Pygame

Install Pygame with:

```bash
pip install pygame
```

---

## How to Run

```bash
python cell_simulator.py
```

---

## Controls

| Key / Action | Effect |
|---|---|
| `Click` on an organelle | Shows name and description at the bottom |
| `Click` on the nucleus | Shows nucleus info |
| `D` | Starts cell division animation |
| `R` | Resets the division back to a single cell |
| Close window | Exits the simulation |

---

## Cell Division Phases

| Phase | What happens |
|---|---|
| Phase 1 | Cell membrane and nucleus stretch horizontally |
| Phase 2 | Cell pinches in the middle; two nuclei form; organelles migrate to each side |
| Phase 3 | Two daughter cells appear, each with their own nucleus and organelles |

Press **R** to reset after division completes.

---

## Project Structure

```
cell_simulator.py   # Main simulation file (single script)
README.md
```

---

## Organelles Included

| Organelle | Key Function |
|---|---|
| Nucleus | Control center; contains DNA |
| Mitochondria | ATP production via cellular respiration |
| Golgi Apparatus | Sorts and packages proteins for secretion |
| Lysosome | Breaks down waste using digestive enzymes |
| Rough ER | Transports ribosome-synthesized proteins |
| Smooth ER | Lipid synthesis and detoxification |
| Ribosome | Protein synthesis |
| Centrosome | Organizes mitotic spindle during cell division |
| Vacuole | Temporary storage of water, nutrients, or waste |

---

## License

This project is open for educational use.
