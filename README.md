# Grid Chase with BFS (Shortest-Path Bot)

This project implements a simple grid-based pursuit scenario where a bot computes the shortest path to a player using Breadth-First Search (BFS).

## What this shows
- Modeling a grid as a graph.
- Using BFS to compute shortest paths in unweighted graphs.
- How algorithmic pathfinding can be used for pursuit or evasion logic.

## Problem setup
A grid contains free cells and obstacles.  
A player and a bot start at different positions.  
The bot computes the shortest path to the player using BFS while avoiding obstacles.

## Observtions
When obstacles are sparse, BFS quickly finds a path.
As obstacle density increases, paths become longer or may not exist.

## Why this Project
This project demonstrates practical graph algorithms in a simple game-like setting and highlights how shortest-path methods are used in navigation, robotics, and AI systems.

## How to run
```bash
python main.py --size 10 --obstacles 0.2