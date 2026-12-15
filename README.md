<div align="center">

# Lights Out

![demo](./public/demo.gif)

---

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](https://python.org)
[![PyQt6](https://img.shields.io/badge/PyQt6-FFD43B?style=for-the-badge&logo=Python&logoColor=blue)](https://pypi.org/projects/PyQt6)
[![NumPy](https://img.shields.io/badge/NumPy-013243.svg?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org)
[![uv](https://img.shields.io/badge/uv-261230.svg?logo=uv&logoColor=#de5fe9)](https://docs.astral.sh/uv/)

Lights Out is an electronic puzzle game released by Tiger Electronics in 1995. The game starts with an N x N grid, usually 5x5, of lights in a randomly configured state: on or off. The goal is to turn off all the lights by pressing a sequence of lights that will toggle its direct neighbors. Interestingly, the board can be represented as a matrix, and with the help of some linear algebra we can solve directly for a solution to a given configuration. For those interested, a short explanation of the mathematics behind the solver can be found [here](/public/math.md).

The program simulates the game by creating a random, valid configuration. Additionally, there is a "solver" button that steps through the most efficient solution as well as a "new" button which refreshes the board with a new configuration. 

</div>

## Getting Started

### Prerequisites

Make sure you have [python installed](https://python.org).

uv is optional but will make life easier.
```sh
# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Installation

1. Clone the repo
```sh
git clone https://github.com/Implycitt/LightsOut.git && cd LightsOut
```

2. Sync or venv
```sh
# traditional pip
python3 -m venv .venv && source .venv/bin/activate

# uv
uv sync
```

3. Install the packages
```sh
# if using uv this step is already done
pip install -r requirements.txt     
```

4. run the main .py file
```sh
# without uv
python src/lightsout/__init__.py 

# with uv
uv run lightsout
```

## Resources

* [Physics for the birds](https://www.youtube.com/watch?v=0fHkKcy0x_U) - original video inspiration 
* [MAA](https://people.sc.fsu.edu/~jburkardt/classes/imps_2017/11_28/2690705.pdf)
* [Madsen Lights Out](http://cau.ac.kr/~mhhgtx/courses/LinearAlgebra/references/MadsenLightsOut.pdf)
* [Wolfram Alpha Lights Out](https://mathworld.wolfram.com/LightsOutPuzzle.html)
* [Rebecca S. Meyer's The Game Of Lights Out](https://dc.ewu.edu/cgi/viewcontent.cgi?article=1166&context=theses)
