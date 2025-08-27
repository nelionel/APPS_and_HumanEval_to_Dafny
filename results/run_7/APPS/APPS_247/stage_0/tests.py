import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n0 0\n0 1\n1 1\n1 -1\n2 2\n') == 'YES\n'
    assert solve('5\n0 0\n1 0\n2 1\n1 1\n2 3\n') == 'NO\n'
    assert solve('1\n-1000000000 1000000000\n') == 'YES\n'
    assert solve('5\n2 -1\n-4 1\n0 -9\n5 -9\n9 -10\n') == 'NO\n'
    assert solve('5\n6 1\n10 5\n10 -2\n-2 -10\n-4 -9\n') == 'YES\n'
    assert solve('5\n-10 3\n4 -5\n-9 5\n-5 -3\n-4 -6\n') == 'NO\n'
    assert solve('5\n2 9\n-1 -4\n-3 -8\n-4 8\n7 2\n') == 'NO\n'
    assert solve('10\n315 202\n315 203\n315 204\n-138 -298\n-136 -295\n-134 -292\n-132 -289\n-130 -286\n-128 -283\n-126 -280\n') == 'YES\n'
    assert solve('10\n416 -473\n-162 491\n-164 488\n-170 479\n-166 485\n-172 476\n416 -475\n416 -474\n-168 482\n-160 494\n') == 'YES\n'
    assert solve('6\n0 0\n1 1\n0 1\n1 0\n0 2\n2 0\n') == 'NO\n'
    assert solve('5\n3 3\n6 3\n0 0\n10 0\n-10 0\n') == 'YES\n'
    assert solve('1\n0 0\n') == 'YES\n'
    assert solve('10\n0 0\n1 0\n0 1\n0 2\n2 0\n3 0\n0 3\n0 4\n4 0\n0 -10000000\n') == 'YES\n'
    assert solve('6\n0 0\n0 1\n0 2\n1 1\n1 2\n2 1\n') == 'NO\n'
    assert solve('6\n0 -1\n1 -1\n3 3\n2 0\n-2 -2\n1 -2\n') == 'NO\n'
    assert solve('5\n1000000000 1000000000\n999999999 999999999\n999999999 999999998\n-1000000000 1000000000\n-1000000000 999999999\n') == 'NO\n'
    assert solve('5\n0 0\n1 0\n0 1\n1 1\n-1 1\n') == 'YES\n'
    assert solve('6\n0 0\n0 1\n0 -1\n1 1\n1 -1\n2 -1\n') == 'NO\n'
    assert solve('4\n0 0\n0 1\n1 0\n1 1\n') == 'YES\n'
    assert solve('6\n0 0\n1 0\n2 1\n1 1\n0 1\n6 0\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
