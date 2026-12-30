readme_content = """# Support Triage Agent

## Overview
A Python project for processing support cases.

## Technologies
- Python
- CSV
- pathlib

## How to Run
python .\\data\\source\\bounded_tools.py

## Output
Total cases: 24
"""

with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme_content)

print("README.md generated successfully!")