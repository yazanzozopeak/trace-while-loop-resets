---
name: trace-while-loop-resets
description: Diagnose a Python while loop that repeats after a reset before continue, or exits with break. Trace the guard and all state it depends on with a bounded synthetic reproduction. Not a general profiler or proof that arbitrary code never terminates.
---

# Trace while-loop resets

1. Make a safe minimal example rather than running the original loop unbounded. Keep a step budget outside the state that is reset.
2. Record the guard inputs and result before each body execution. Log the counter change, reset, and control transfer as distinct events. A loop-back reevaluates the condition; `break` exits the innermost loop without that reevaluation.
3. Compare otherwise identical runs. Keep the reset on the break variant so the comparison isolates the control transfer. Add a third run in which `continue` preserves the counter: the next guard must become false.
4. Mark repeated state only when all relevant guard/body state is captured. I/O, clocks, random values and external changes can invalidate recurrence; a budget stop alone is not proof of nontermination.
5. Use `python loop_trace.py` for an original fixed fixture. Treat its trace as demo evidence, not results from the user's repository.

## Short visual explanation

Show REPEAT first, EXIT second. On both tracks show 3→0 as a separate reset beat. The repeating track rechecks 0 < 3; the exit track leaves immediately. Add the no-reset control in the end card. Never label continue itself an infinite loop.
