# Time and Space Complexity

| Assignment | Algorithm | Time Complexity | Space Complexity |
|---|---|---|---|
| 1 | Vacuum Cleaner Agent | O(1) | O(1) |
| 2 | Breadth First Search (BFS) | O(V + E) | O(V) |
| 2 | Depth First Search (DFS) | O(V + E) | O(V) |
| 3 | Uniform Cost Search (UCS) | O((V + E) log E)* | O(V + E)* |
| 4 | Greedy Best-First Search | O(E + V log V) | O(V) |
| 4 | A* Search | O((V + E) log E) | O(V + E) |
| 5 | Hill Climbing (8 Queens) | O(K × N⁶) | O(N) |
| 6 | Map Coloring (CSP) | O(Cᴿ × (R + E)) | O(R) auxiliary; O(R + E) including graph |
| 7 | AI-Based Document Generator | O(D + O) local processing | O(D + O) |
| 8 | AI Code Generator and Reviewer | O(P + S + Q) local processing | O(P + S + Q) |
| 9 | AI Unit-Test Generation and Bug Detection | O(S + T + B) local processing | O(S + T + B) |

## Notations

- **V** – Number of vertices
- **E** – Number of edges
- **N** – Chessboard size (8)
- **K** – Maximum number of random restarts
- **R** – Number of regions
- **C** – Number of available colors
- **D** – Project description and prompt length
- **O** – Generated document output length
- **P** – Programming requirement and prompt length
- **S** – Source-code length
- **Q** – Generated code-review response length
- **T** – Generated unit-test output length
- **B** – Generated bug-report length

## Notes

1. Assignment 1 has two rooms, so its time and space complexity are constant, O(1).
2. Assignment 3 uses a priority queue and stores complete paths in queue entries. The stated bound is the standard graph-search bound; copying complete paths can add extra time and memory overhead in this particular implementation.
3. Assignment 5 uses a conservative worst-case bound. Each heuristic evaluation takes O(N²), and one full neighbor search takes O(N⁴). Across at most O(N²) improving moves per restart and K restarts, the bound is O(K × N⁶).
4. Assignment 6 has exponential worst-case time because it may try different color combinations. Its auxiliary space excludes the graph; including graph storage requires O(R + E).
5. Assignments 7, 8, and 9 use the Gemini API. Their listed complexities describe local processing and storage only. Actual API response time depends on network latency and model processing, so it has no fixed Big-O bound in these programs.
6. For Assignment 4, the complexity depends on the priority-queue operations and the implementation's visited/parent handling. A* may insert multiple frontier entries for a node when a better path is found.
