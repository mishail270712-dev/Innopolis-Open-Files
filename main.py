def calculate_potential(s):
    if not s:
        return 0
    potential = 1
    for i in range(1, len(s)):
        if s[i] != s[i - 1]:
            potential += 1
    return potential

def solve():
    n = int(input())
    s = input().strip()

    if n == 1:
        print(0)
        return

    min_potential = float('inf')
    potential_to_ops = {}

    doubled_s = s + s

    initial_potential = calculate_potential(s)
    min_potential = initial_potential
    potential_to_ops[initial_potential] = [0]

    for i in range(1, n):
        rotation_str = doubled_s[i:i+n]
        potential = calculate_potential(rotation_str)
        
        if potential < min_potential:
            min_potential = potential

        ops_right = (n - i) % n
        ops_left = i
        if ops_right <= ops_left:
            ops = ops_right
        else:
            ops = -ops_left

        if potential not in potential_to_ops:
            potential_to_ops[potential] = []
        potential_to_ops[potential].append(ops)

    target_ops_list = potential_to_ops.get(min_potential, [])
    best_ops = float('inf')
    
    for ops in target_ops_list:
        abs_ops = abs(ops)
        if abs_ops < abs(best_ops) or (abs_ops == abs(best_ops) and ops >= 0 and best_ops < 0):
            best_ops = ops

    print(best_ops)

solve()