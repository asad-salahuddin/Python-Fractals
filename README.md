# Fractal simulators

Two Python simulations show how a random sequence of simple moves can produce a recognisable shape. Each step starts from the point reached on the previous one.

| Sierpiński triangle | Barnsley fern |
| :---: | :---: |
| <img src="docs/triangle.png" alt="Green Sierpiński triangle with repeating triangular gaps on a black background" width="360"> | <img src="docs/fern.png" alt="Barnsley fern plotted with equal units on both axes" width="216"> |
| 140,000 steps in Pygame | 1,000,000 points in Matplotlib |

## How the shapes emerge

**Sierpiński triangle.** Start at the top vertex. Pick one of the three corners with equal probability, move halfway towards it and draw a point. Each choice maps the triangle into a smaller copy at one corner. None of the three copies covers the centre. Repeating the rule leaves the same gap at smaller scales.

**Barnsley fern.** Choose one of four affine transformations at each step. One draws the stem (1%), one produces smaller copies of the fern (85%) and two form the left and right leaflets (7% each). The plot uses equal scales on both axes to preserve the proportions.

## Run locally

Tested with Python 3.13 on Windows. From the repository folder, run these commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe "Sierpinskis triangle.py"
```

Close the triangle window to stop it. To plot the fern, run the following command in the same folder.

```powershell
.\.venv\Scripts\python.exe "Barnsley fern.py"
```

The triangle draws 10,000 points per frame. The fern computes all its points before opening the plot, so the window may take a few seconds to appear.
