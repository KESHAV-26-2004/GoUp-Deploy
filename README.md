# 🎮 GO UP — Web & Windows Deployment

<p align="center">
  <b>Deployment & Distribution Repository for GO UP (2D Vertical Platformer built with Python & Pygame)</b>
</p>

<p align="center">

[![Play Online](https://img.shields.io/badge/Play_Online-GitHub_Pages-brightgreen?style=for-the-badge&logo=github)](https://keshav-26-2004.github.io/GoUp-Deploy/)
[![Case Study](https://img.shields.io/badge/Case_Study-Portfolio-0ea5e9?style=for-the-badge&logo=vercel)](https://keshav-developer.vercel.app/projects/go-up-game)
[![Download Windows](https://img.shields.io/badge/Download-Windows_.exe-blue?style=for-the-badge&logo=windows)](https://github.com/KESHAV-26-2004/GoUp-Deploy/releases/latest/download/GO_UP.exe)
[![Source Repo](https://img.shields.io/badge/Main_Source-GOUP-orange?style=for-the-badge&logo=github)](https://github.com/KESHAV-26-2004/GOUP)

</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pygame](https://img.shields.io/badge/Engine-Pygame-green)
![Pygbag](https://img.shields.io/badge/Web-Pygbag_WebAssembly-purple)
![PyInstaller](https://img.shields.io/badge/Desktop-PyInstaller_.exe-lightgrey)
![GitHub Actions](https://img.shields.io/badge/CI%2FCD-GitHub_Pages-2088FF)

</p>

* 🌐 **Play in Browser:** [https://keshav-26-2004.github.io/GoUp-Deploy/](https://keshav-26-2004.github.io/GoUp-Deploy/)
* 📖 **Technical Case Study:** [keshav-developer.vercel.app/projects/go-up-game](https://keshav-developer.vercel.app/projects/go-up-game)
* 💾 **Download Windows `.exe`:** [GO_UP.exe (Latest Release)](https://github.com/KESHAV-26-2004/GoUp-Deploy/releases/latest/download/GO_UP.exe)
* 📦 **Main Source Repository:** [KESHAV-26-2004/GOUP](https://github.com/KESHAV-26-2004/GOUP)

---

# 📌 Overview

**GoUp-Deploy** is the dedicated **WebAssembly (browser)** and **Windows executable (`.exe`)** distribution repository for **GO UP** — a fast-paced 2D vertical platformer originally built in Python & Pygame during my first semester of college.

While [KESHAV-26-2004/GOUP](https://github.com/KESHAV-26-2004/GOUP) holds the original desktop codebase and demo media, this repository contains the **cross-platform deployment build** engineered to run smoothly both inside a browser and as a standalone Windows application with zero setup.

---

# 🛠 How It Was Adapted for Deployment

| Challenge in Original Desktop Build | Solution in `GoUp-Deploy` |
| :--- | :--- |
| Synchronous `while` loops & `time.sleep()` freeze browser tabs | Converted all menus and gameplay loops to `async def` with `await asyncio.sleep(0)` for **Pygbag** |
| Disk `.txt` files (`y_score.txt`, `Color_c.txt`, `character.txt`) & `os.listdir` | Replaced with in-memory state variables and explicit sprite lists for WASM compatibility |
| PyInstaller `--onefile` temporary extraction paths | Added `resource_path()` supporting `sys._MEIPASS`, Python, and Pygbag |
| Repeated per-frame image loads & heavy mask checks in WASM | Preloaded UI assets once at startup and added AABB `colliderect` pre-checks before `collide_mask` |
| System font dependency & `.mp3` browser quirks | Switched to browser-safe `pygame.font.Font(None, ...)` and `.wav` `pygame.mixer.Sound` effects |
| Large `1650×950` canvas on smaller screens | Enabled `pygame.SCALED` on desktop and viewport scaling in Pygbag |

---

# 🎮 Controls & Features

| Key | Action |
| :--- | :--- |
| `←` / `A` | Move Left |
| `→` / `D` | Move Right |
| `Space` / `W` | Jump (press twice for Double Jump) |
| `ESC` | Back / Return to Menu |

* **4 Playable Characters:** Ninja Frog, Virtual Guy, Mask Dude, Pink Man
* **4 Background Themes:** Blue, Brown, Green, Pink
* **Audio Controls:** In-game mute/unmute toggle (`M` / `U` or UI button)
* **Escalating Difficulty:** Rising camera speed as you double-jump higher + animated fire traps

---

# 📂 Repository Structure

```text
GoUp-Deploy/
│
├── .github/workflows/
│   └── pages.yml         # Automated GitHub Pages deployment for build/web
├── assets/               # Game sprites, backgrounds, UI buttons, and .wav audio
├── build/web/            # Compiled Pygbag WebAssembly bundle (index.html, .apk, favicon)
├── GO_UP.spec            # PyInstaller spec for Windows single-file executable
├── main.py               # Unified async entrypoint (Web + Desktop)
├── .gitignore            # Excludes build_exe/, dist/, and web-cache/
└── README.md
```

---

# ▶️ Running & Rebuilding Locally

### Play the Web Build Locally
```bash
python -m http.server 8000 --directory build/web
```
Open **`http://127.0.0.1:8000`** in your browser *(use `127.0.0.1` instead of `localhost` so Pygbag loads Pygame from its CDN).*

### Rebuild Web Bundle (Pygbag)
```bash
pip install pygbag
python -m pygbag --build .
```

### Rebuild Windows `.exe` (PyInstaller)
```bash
pip install pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name GO_UP --add-data "assets;assets" --workpath build_exe main.py
```
The executable is generated at `dist/GO_UP.exe` (distributed via [GitHub Releases](https://github.com/KESHAV-26-2004/GoUp-Deploy/releases)).

---

# 👨‍💻 Author

**Keshav Verma**  
B.Tech Computer Science & Engineering, Bennett University  
Full-Stack Developer & AI Engineer  
🌐 Portfolio: [keshav-developer.vercel.app](https://keshav-developer.vercel.app/)  
🔗 LinkedIn: [linkedin.com/in/keshav262004](https://www.linkedin.com/in/keshav262004)  
💻 GitHub: [@KESHAV-26-2004](https://github.com/KESHAV-26-2004)

---

# ⭐ Support

If you enjoyed playing **GO UP**, consider giving a **star ⭐** to [KESHAV-26-2004/GOUP](https://github.com/KESHAV-26-2004/GOUP)!
