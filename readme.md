
# 🧬 DNA Sequence Generator

## Combinatorics Mini-Project

This project is a Python application developed with Streamlit.
It generates DNA sequences under different combinatorial constraints.

The DNA alphabet is:

`Σ = {A, C, G, T}`

## Objectives

The application studies seven sets of DNA sequences:

- **A:** All sequences of length n.
- **B:** Sequences of length n without the letter A.
- **C:** Sequences of length n containing an odd number of A.
- **D:** Sequences of length n without two consecutive T.
- **E:** Sequences of length n without the motif TAG.
- **F:** Sequences of length 10 containing exactly 2 A, 4 C, 3 G and 1 T.
- **G:** Sequences of length n containing exactly k bases in {C, G}.

## Technologies

- Python
- Streamlit
- itertools
- math
- CSV

## Installation

Open a terminal in the project folder.

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

Execute:

```bash
streamlit run app.py
```

The application will open in your web browser.

## Features

- Modern graphical interface.
- Navigation between sets A to G.
- User input for n and k.
- Mathematical counting.
- Recursive/combinatorial sequence generation.
- Comparison between theoretical and generated counts.
- CSV export of generated sequences.

## Author

Combinatorics Mini-Project
