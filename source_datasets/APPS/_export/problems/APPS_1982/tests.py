import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3 1\n4 2\n10 3\n10 2\n16 4\n16 5\n') == 'YES\nYES\nNO\nYES\nYES\nNO\n'
    assert solve('1\n994999 23\n') == 'YES\n'
    assert solve('11\n4 2\n4 2\n4 2\n4 2\n4 2\n4 2\n4 2\n4 2\n4 2\n4 2\n4 2\n') == 'YES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\nYES\n'
    assert solve('1\n1000000 6326\n') == 'NO\n'
    assert solve('1\n10000000 3164\n') == 'NO\n'
    assert solve('1\n1926 817\n') == 'NO\n'
    assert solve('1\n9999999 9999997\n') == 'NO\n'
    assert solve('1\n10000000 9999998\n') == 'NO\n'
    assert solve('1\n2 65536\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
