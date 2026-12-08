# AL-2 log: algorithm lessons 09-16

## Files written
All under `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/algorithm-coding/lessons/`:
09-sorting, 10-binary-search, 11-bit-manipulation, 12-math-and-randomness, 13-recursion-and-backtracking, 14-trees-and-bst, 15-lca-and-binary-lifting, 16-tries (each `.md`). The 00-index was not touched.
Each lesson has: idea, analogy, diagram (ASCII and Mermaid), signals, template code, thought process with complexity, dry runs, common mistakes, "How it shows up in the interview", 8 practice problems, "Say it like this".

## Sources read
- Rubrik doc (PDF, extracted with PDFKit): Algo Coding section (the five topics, the left-complete tree sample question).
- SDE2 pack (PDF, extracted): DSA bank B1 to B18, Tier 2 and Tier 3 lists, F1 to F4.
- Rules file `00-ai-rules.md`: section headings and the style of the existing lesson 05 (read for format).
- No OSTEP link was opened. The algorithm lessons did not need them.
- No web pages were opened. Other facts come from general knowledge. Those that are not from a source are tagged [GUESS] in the lessons.
- I did not read the System Coding handoff.

## Scripts run (python3 3.12, `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`)
Real output is pasted under "Test run" in each lesson. The build script ran every script again and inserted the output.

| Script | Lesson | Result |
|---|---|---|
| c09_sort.py | 09 | PASS |
| c10_bs.py | 10 | PASS |
| c11_bits.py | 11 | PASS |
| c12_math.py | 12 | PASS (random tests use wide margins, seeded) |
| c13_rec.py | 13 | PASS |
| c14_tree.py | 14 | PASS |
| c15_lca.py | 15 | PASS |
| c16_trie.py | 16 | PASS |

Scripts and the build script are in `$KIROCREW_SCRATCH/al2/` (`/Users/nvchinta/.kiro/crew/scratch/1b5c1a40/al2/`).

## Skipped or not checked
- No LeetCode numbers were printed except those that the pack itself gives (LC 2249).
- Lesson links point to files by manifest name. Most of those files did not exist when I wrote this; I did not check them.
- The lessons cover the idea and the tools. They do not repeat the full solutions of B01, B04, B05, B13, S00, T03. Only small idea versions are in the code (lattice points, no-repeat random, weighted picker, LCA).
- I did not time the heavy tests beyond the 60 s limit (all took under 1 s).
- Thread code: none in these lessons, except one note about a lock around a trie (no code).
- Dry runs were written by hand and checked against the asserts for the final results, not step by step in a debugger.
- Statements tagged [GUESS] in the lessons are unverified follow-up ideas.
- I did not run git commands and did not spawn subagents.
