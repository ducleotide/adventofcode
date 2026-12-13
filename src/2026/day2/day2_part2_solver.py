"""
This was generated using opencode.ai pointing to lemonade server running Mellum 2.1 Thinking
"""

from collections import Counter

def solve():
    import sys
    # read input file
    try:
        import os
        script_dir = os.path.dirname(os.path.abspath(__file__))
        input_path = os.path.join(script_dir, 'input.txt')
        with open(input_path, 'r') as f:
            data = f.read()
    except FileNotFoundError:
        with open('input.txt', 'r') as f:
            data = f.read()
    
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    valid = set(colors)
    program = ''.join(ch for ch in data if ch in valid)
    
    counts = Counter(program)
    # ensure all colors have entry
    for c in colors:
        counts.setdefault(c, 0)
    
    idx = {c: i for i, c in enumerate(colors)}
    
    current = 'r'
    total = 0
    
    while sum(counts.values()) > 0:
        best_c = None
        best_dist = -1
        for c in colors:
            if counts[c] == 0:
                continue
            # compute distance from current to c
            cur_idx = idx[current]
            c_idx = idx[c]
            dist = (c_idx - cur_idx) % 6
            if dist == 0:
                dist = 6
            if dist > best_dist:
                best_dist = dist
                best_c = c
        # use best_c
        counts[best_c] -= 1
        total += best_dist
        current = best_c
    
    print(total)

def main():
    solve()

if __name__ == "__main__":
    main()