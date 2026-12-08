# Log: AL-3 (algorithm lessons 17-23)

## Files written (under algorithm-coding/lessons/)
17-graphs-bfs-dfs.md, 18-topological-sort-and-union-find.md, 19-shortest-paths-dijkstra-and-a-star.md, 20-dynamic-programming.md, 21-greedy-intervals-and-line-sweep.md, 22-segment-tree-and-fenwick-tree.md, 23-design-data-structures-lru-and-snapshots.md

## Sources read
- Rubrik interview doc, Algo Coding section (topics: DFS, BFS, Dijkstra, A*, Trie, DP and recursion). Extracted with PDFKit.
- SDE2 research pack, DSA bank (B3, B7, B10, B16, B18 wording; LC 146, 715, 1146, 276, 2193 numbers come from the pack only).
- Not opened: the system-coding handoff md, the rules file, OSTEP (not needed for these lessons). Web pages: none.

## Scripts run (python3 3.12, 60 s alarm), real output pasted in each lesson
| Script | Lesson | Result |
|---|---|---|
| g17.py | 17 | pass, exit 0 |
| t18.py | 18 | pass, exit 0 |
| d19.py | 19 | pass, exit 0 |
| a19.py | 19 | pass, exit 0 (Dijkstra popped 92, A* 82; open grid 46 vs 10) |
| dp20.py | 20 | pass, exit 0 |
| g21.py | 21 | pass, exit 0 |
| s22.py | 22 | pass, exit 0 (includes 500-step random check vs a list) |
| d23.py | 23 | pass, exit 0 |

Scripts and the assembler live in $KIROCREW_SCRATCH (/Users/nvchinta/.kiro/crew/scratch/45c27a32/c).

## Skipped or not checked
- No LeetCode numbers printed except those the pack states; others left as titles.
- Did not open the question files by other authors (they may not exist yet); links use manifest names. Statements about T01 (greedy) and the sparse-table remark are marked [GUESS].
- No Dijkstra or A* question appears in the pack's bank; lesson 19 says so.
- No threaded code written; lesson 23 notes the lock and GIL point only.
- Diagrams are hand-drawn; the Mermaid blocks were not rendered.
- Did not read 00-ai-rules.md or the system-coding handoff, so rules 3, 4, 10, 11 were followed from the brief only.
- A first shell call was blocked by a safety rule (heredoc misread); files were then written with the file tool.
