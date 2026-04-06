# 🌌 N-Body Gravity Simulation

An interactive gravitational simulation built with Python and Pygame, featuring realistic N-body physics, visual orbital trails, collision detection, and multiple preset scenarios.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame--CE-2.5.7-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

## ✨ Features

- **Realistic Physics** - Newton's law of gravitation with Velocity Verlet integration for stable orbits
- **Visual Orbital Trails** - Fading trail effects showing the path of each body
- **Collision Detection** - Bodies merge on impact with mass and momentum conservation
- **Interactive Controls** - Click and drag to place new bodies with initial velocity
- **Camera System** - Pan, zoom, and explore the simulation space
- **5 Preset Scenarios** - Pre-configured simulations to explore immediately
- **Real-time Info** - Hover over bodies to see mass, velocity, and position
- **Customizable** - Toggle trails, gravity lines, pause/play, and more

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/KennedyaKennedy/GravitySim.git
cd GravitySim

# Install dependencies
pip install -r requirements.txt

# Run the simulation
python main.py
```

## 🎮 Controls

| Action | Control |
|--------|---------|
| Place Body | **Left Click + Drag** (drag direction = velocity) |
| Remove Body | **Right Click** on body or **Delete** when hovering |
| Pause/Play | **Space** |
| Next Preset | **Tab** |
| Load Preset 1-5 | **1-5** keys |
| Zoom | **Mouse Scroll** |
| Pan Camera | **Middle Mouse Drag** or **WASD** |
| Toggle Trails | **T** |
| Toggle Gravity Lines | **G** |
| Clear All Bodies | **C** |
| Reset Current Preset | **R** |
| Hide/Show UI Panel | **H** |

## 🌟 Preset Scenarios

### 1. Solar System ☀️
Sun with 8 planets at scaled distances and masses, each with proper orbital velocity.

### 2. Binary Stars ⭐⭐
Two stars orbiting each other with three planets in stable orbits around the binary pair.

### 3. Figure-8 🔄
The famous three-body choreographic solution where three equal masses trace a figure-8 pattern.

### 4. Random Cluster 🌠
A central massive body surrounded by 50 randomly distributed orbiting bodies.

### 5. Slingshot 🚀
A star, planet, and comet demonstrating gravitational slingshot mechanics.

## 📐 Physics Details

- **Integration Method**: Velocity Verlet (symplectic, energy-conserving)
- **Force Law**: F = G × (m₁ × m₂) / (r² + ε²)
- **Softening Parameter**: ε = 5.0 (prevents singularities at close range)
- **Gravitational Constant**: G = 1.0 (simulation units)
- **Time Step**: dt = 0.5 (3 sub-steps per frame)
- **Collision**: Inelastic merging with conservation of mass and momentum

## 📁 Project Structure

```
GravitySim/
├── main.py              # Entry point, game loop, event handling
├── body.py              # Body class (mass, position, velocity, rendering)
├── simulation.py        # Physics engine + Camera class
├── presets.py           # Preset scenarios
├── ui.py                # UI overlay (controls, info panel)
└── requirements.txt     # Dependencies
```

## 🎨 Visual Design

- **Deep space background** with scattered stars
- **Mass-based coloring**: Blue (small) → Green → Yellow → Orange → White (stars)
- **Glow effects** on massive bodies (stars)
- **Fading alpha trails** showing orbital paths
- **Velocity preview** when placing new bodies
- **Responsive UI panel** with real-time stats

## 🛠️ Customization

You can easily modify the simulation parameters in the source files:

```python
# In simulation.py - adjust physics
simulation = Simulation(G=1.0, softening=5.0, dt=0.5)

# In body.py - adjust trail length
self.max_trail = 200

# In main.py - adjust simulation speed
steps_per_frame = 3
```

## 📸 Screenshots

> Add your screenshots here! The simulation features a dark space background with colorful orbiting bodies, glowing stars, and fading orbital trails.

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Pygame Community Edition](https://github.com/pygame-community/pygame-ce) for the game framework
- The famous [Figure-8 three-body solution](https://en.wikipedia.org/wiki/Three-body_problem#Special_case_solutions) discovered by Chenciner and Montgomery (2000)
- Newton's law of universal gravitation

---

<div align="center">
  <strong>⭐ If you enjoy this simulation, give it a star!</strong>
</div>
