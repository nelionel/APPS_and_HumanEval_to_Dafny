import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1\n1 1 1\n4\n') == 'YES\n'
    assert solve('1 1 3\n2 3 4\n2\n') == 'YES\n'
    assert solve('1 0 0\n1 0 0\n1\n') == 'NO\n'
    assert solve('0 0 0\n0 0 0\n1\n') == 'YES\n'
    assert solve('100 100 100\n100 100 100\n100\n') == 'YES\n'
    assert solve('100 100 100\n100 100 100\n1\n') == 'NO\n'
    assert solve('1 10 100\n100 10 1\n20\n') == 'NO\n'
    assert solve('1 1 1\n0 0 0\n1\n') == 'YES\n'
    assert solve('0 0 0\n1 1 1\n1\n') == 'YES\n'
    assert solve('5 5 5\n0 0 0\n2\n') == 'NO\n'
    assert solve('0 0 0\n10 10 10\n2\n') == 'NO\n'
    assert solve('21 61 39\n63 58 69\n44\n') == 'YES\n'
    assert solve('18 95 4\n7 1 75\n46\n') == 'YES\n'
    assert solve('64 27 81\n72 35 23\n48\n') == 'YES\n'
    assert solve('6 6 6\n11 11 11\n7\n') == 'NO\n'
    assert solve('1 2 3\n2 4 6\n3\n') == 'NO\n'
    assert solve('1 2 3\n2 4 6\n4\n') == 'YES\n'
    assert solve('99 99 99\n99 99 99\n89\n') == 'NO\n'
    assert solve('5 0 0\n15 0 0\n2\n') == 'NO\n'
    assert solve('10 10 10\n0 0 0\n1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
