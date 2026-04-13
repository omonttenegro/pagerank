# PageRank

A Python project developed for **CS50’s Introduction to Artificial Intelligence with Python**, focused on implementing the **PageRank** algorithm to estimate the relative importance of linked web pages.

## Overview

This project analyses a corpus of HTML pages and computes PageRank values using two different approaches:

- **Sampling** — simulates a random surfer navigating through linked pages
- **Iteration** — repeatedly updates PageRank values until convergence

The project demonstrates how page importance can be estimated from the link structure of a network.

## Main Features

- parsing HTML pages to extract links
- building a link graph from a corpus
- transition model with damping factor
- PageRank estimation by random sampling
- PageRank computation by iterative convergence
- handling of pages with no outgoing links

## Technologies Used

- **Python**
- Graph-based reasoning
- Probability
- Markov chain concepts
- Algorithmic simulation

## Repository Structure

```text
pagerank/
├── README.md
├── pagerank.py
├── corpus/
│   ├── 1.html
│   ├── 2.html
│   ├── 3.html
│   ├── 4.html
│   ├── ai.html
│   ├── algorithms.html
│   ├── bfs.html
│   ├── c.html
│   ├── dfs.html
│   ├── games.html
│   ├── inference.html
│   ├── logic.html
│   ├── minimax.html
│   ├── minesweeper.html
│   ├── programming.html
│   ├── python.html
│   ├── recursion.html
│   ├── search.html
│   └── tictactoe.html
└── .gitignore
```

## How to Run

Run the script by passing the corpus directory as argument:

```bash
python pagerank.py corpus
```

The program will output PageRank values computed using:

1. sampling
2. iterative updates until convergence

## How It Works

### Sampling
The sampling method simulates a random surfer that:

- starts on a random page
- follows links with a given damping probability
- randomly jumps to any page with the remaining probability

By repeating this process many times, the algorithm estimates the probability of visiting each page.

### Iteration
The iterative method starts by assigning equal rank to all pages and repeatedly updates each page’s score based on:

- the rank of pages linking to it
- the number of outgoing links from those pages
- the damping factor

The process stops when all PageRank values change by less than a small threshold.

## Author

**André Montenegro**
