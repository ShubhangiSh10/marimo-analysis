# -------------------------------------------------------------
# Interactive Data Analysis Notebook (Marimo)
# Author: Shubhangi Sharma
# Required Email: 22f2000167@ds.study.iitm.ac.in
#
# This notebook demonstrates:
# - Reactive variable dependencies
# - An interactive slider widget
# - Dynamic markdown output based on widget value
# - Clear documentation of data flow between cells
#
# NOTE: Run using:
#   uvx marimo edit analysis.py
# -------------------------------------------------------------

import marimo as mo

# -------------------------------------------------------------
# CELL 1: User Input Widget
# This slider is the primary interactive control.
# Other cells will reactively update based on its value.
# -------------------------------------------------------------
slider = mo.ui.slider(start=1, stop=100, step=1, value=25)
slider

# -------------------------------------------------------------
# CELL 2: Computation depending on CELL 1 value
# This cell computes a dependent variable, demonstrating
# Marimo's reactive and reproducible environment.
# -------------------------------------------------------------
result = slider.value ** 2
result

# -------------------------------------------------------------
# CELL 3: Dynamic Markdown Output
# Updates automatically when the slider moves.
# Demonstrates self-documenting analytics and interactivity.
# -------------------------------------------------------------
mo.md(
    f"""
## 📈 Interactive Data Relationship Demo

You selected:

➡️ **{slider.value}**

Computed value:

{slider.value}² = {result}


### Visual Scale Meter:
{'🟩' * (slider.value // 5)}

---

This demonstrates:

- Reactive execution  
- Variable dependencies  
- Interactive UI  
- Automatic re-rendering  
"""
)
