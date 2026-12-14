"""Bounded synthetic trace; does not execute arbitrary user code."""
import json

def trace(mode, budget=7):
    if mode not in ('repeat', 'exit', 'control') or type(budget) is not int or budget < 1:
        raise ValueError('invalid mode or budget')
    out = []
    i = 0
    for _ in range(budget):
        out.append(('GUARD_TRUE' if i < 3 else 'GUARD_FALSE', i))
        if i >= 3:
            return out
        i += 1
        out.append(('STEP', i))
        if i != 3:
            continue
        if mode != 'control':
            i = 0
            out.append(('RESET', i))
        if mode == 'exit':
            out.append(('BREAK', i))
            return out
        out.append(('CONTINUE', i))
        continue
    out.append(('BUDGET_STOP', i))
    return out

if __name__ == '__main__':
    print(json.dumps({name: trace(name) for name in ('repeat', 'exit', 'control')}, indent=2))
