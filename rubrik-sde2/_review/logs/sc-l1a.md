# Log: SC-L1a (OSTEP intro, CPU virtualization, time-keeping)

## Files written (all under system-coding/lessons/1-virtualization/)

00-index.md, 01-what-an-os-does.md, 02-processes-and-process-api.md, 03-limited-direct-execution-and-context-switch.md, 04-cpu-scheduling-basics.md, 05-mlfq-lottery-stride.md, 06-multi-cpu-scheduling.md, 07-time-keeping-and-clocks.md.
The index also lists SC-L1b's lessons 08-17 by manifest name. I did not write or edit any other file.

## Sources read (opened and text-extracted or fetched)

OSTEP page https://pages.cs.wisc.edu/~remzi/OSTEP/ (link list read). Chapters (PDF, extracted with PDFKit):
- preface.pdf (Preface)
- dialogue-threeeasy.pdf (Ch 1)
- intro.pdf (Ch 2)
- dialogue-virtualization.pdf (Ch 3)
- cpu-intro.pdf (Ch 4)
- cpu-api.pdf (Ch 5)
- cpu-mechanisms.pdf (Ch 6)
- cpu-sched.pdf (Ch 7)
- cpu-sched-mlfq.pdf (Ch 8)
- cpu-sched-lottery.pdf (Ch 9, includes stride and CFS in this version, 1.20)
- cpu-sched-multi.pdf (Ch 10)
- cpu-dialogue.pdf (Ch 11)

Read in full or in the parts I cite: the dialogues in full; the other chapters by searching for headings, rules, figures and asides, then reading those passages. I did not read every paragraph of every chapter. Fully read passages: MLFQ rules, lottery and stride sections, CFS section, SQMS/MQMS/work stealing/Linux schedulers, LDE protocol and context switch, process states, fork/wait/exec/pipe/signals, scheduling metrics.

Site's own pages:
- Homework page https://pages.cs.wisc.edu/~remzi/OSTEP/Homework/homework.html (read)
- Projects: https://github.com/remzi-arpacidusseau/ostep-projects (README top read)
- News/errata: https://pages.cs.wisc.edu/~remzi/OSTEP/combined.html (top read)
- For Teachers: the "INSTRUCTORS" note on the main page (read)
- Skipped by instruction: shop, merch, donate, book-purchase links, other-books list.

Code and simulators (raw files from github.com/remzi-arpacidusseau): ostep-code `cpu-api` p1.c-p4.c (p2, p3, p4 read; p1 only line count); ostep-homework `process-run.py`, `scheduler.py`, `mlfq.py`, `lottery.py`, `multi.py` and the READMEs for cpu-intro, cpu-sched, cpu-sched-mlfq, cpu-sched-lottery, cpu-sched-multi (downloaded; the READMEs were not read closely). I ran process-run.py, scheduler.py (FIFO, RR), mlfq.py, lottery.py and multi.py with -c and compared them with my own numbers. The `cpu-sched-lottery` folder in ostep-code was not opened.

Other: Python 3.12 time module docs https://docs.python.org/3.12/library/time.html (quoted facts for time, monotonic, perf_counter, sleep). Dharini's inputs: Rubrik interview doc (Time-Keeping and sample IP-counter question), SDE2 pack (grepped), the handoff md (grepped), 00-ai-rules.md (sections 3, 4, 10, 11).

## Scripts run (Python 3.12.9, `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`; final run, all rc=0 with all asserts passing)

| Script | Lesson | Result |
|---|---|---|
| l01_a_virtual_peach.py | 01 | pass |
| l01_b_race.py | 01 | pass |
| l01_c_syscall_cost.py | 01 | pass |
| l02_a_fork_wait.py | 02 | pass |
| l02_b_exec_redirect.py | 02 | pass |
| l02_c_pipe_pipeline.py | 02 | pass |
| l02_d_signals_zombie.py | 02 | pass |
| l02_e_subprocess.py | 02 | pass |
| l02_f_process_states.py | 02 | pass |
| l03_a_toy_lde.py | 03 | pass |
| l03_b_switch_cost.py | 03 | pass |
| l04_a_scheduler.py | 04 | pass |
| l05_a_mlfq.py | 05 | pass |
| l05_b_lottery_stride.py | 05 | pass |
| l05_c_cfs.py | 05 | pass |
| l06_a_multi_cpu.py | 06 | pass |
| l07_a_clocks.py | 07 | pass |
| l07_b_step_slew.py | 07 | pass |
| l07_c_sleep_timeout.py | 07 | pass |
| l07_d_delay_queue.py | 07 | pass |
| l07_e_timer_wheel.py | 07 | pass |
| l07_f_sliding_window.py | 07 | pass |

The "Test run" blocks in the lessons are the real output of the final run (built by a script from the saved outputs). Scripts were kept in the scratch folder; the code blocks in the lessons are copies of them.

Failures fixed on the way: l02_d first used `ps`, which my sandbox blocked, then `os.waitid`, which is missing on macOS; it now uses a pipe plus `os.kill(pid, 0)`. l02_f had a wrong end state. l06 had a wrong assert and a stealing bug (two CPUs stole the same job back in one tick). l07_b slew test needed a finer tick.

## Things to know

- Timing numbers (sleep, syscall, switch) vary per run. A few lesson sentences mention an earlier run next to the pasted one. Asserts never check exact timings.
- Thread code uses only Thread, Lock, Condition, deque, heapq, time.monotonic. Each says what the lock guards, joins its threads, and tells the reader to ask which classes are allowed.
- Marked [GUESS]: NTP slew limits (about 500 ppm), whether monotonic is slewed on Linux, tick rates of macOS and Linux, copy-on-write on fork, exec keeping PID and file descriptors (standard UNIX, not quoted from the chapter), "lessons priority order" in the index, the stride new-job fix (usual rule, not quoted), suspended-time behavior of monotonic.
- MLFQ: my simulator uses allotment = one quantum. The real mlfq.py run used allotment 2 quanta, so the traces differ; the lesson says so.
- I cited no LeetCode numbers. Question files are linked by manifest name; they may not exist yet. Links to `../2-concurrency/...` files and SC-L1b lessons are also by manifest name.
- No invented names, no URLs invented.

## Skipped or not checked

- Did not read every paragraph of every chapter; skipped ch 4-5 homework text, the "advanced" parts of ch 10 beyond the sections cited, and the READMEs in detail.
- The `ostep-code/cpu-sched-lottery` folder, the HTML videos on the homework page, and the Projects repo beyond its README top were not opened.
- No dependence on anything outside the sandbox; I did not check the lessons with the other authors' files (they may not exist yet), so relative links are unchecked.
- No spawned subagents, no git add, commit or push.
- Did not run a second review round (fact-checker and strict-interviewer pass from the rules file section 9). One self-check pass was done on numbers against simulator output and chapter text.
