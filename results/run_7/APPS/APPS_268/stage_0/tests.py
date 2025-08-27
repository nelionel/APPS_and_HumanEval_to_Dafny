import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3 10\n7 2 7 7 4 2\n') == 'YES\n'
    assert solve('6 2 3\n4 5 3 13 4 10\n') == 'YES\n'
    assert solve('3 2 5\n10 16 22\n') == 'NO\n'
    assert solve('8 7 13\n52 85 14 52 92 33 80 85\n') == 'NO\n'
    assert solve('6 4 0\n1 3 2 4 2 1\n') == 'NO\n'
    assert solve('10 4 9\n47 53 33 48 35 51 18 47 33 11\n') == 'NO\n'
    assert solve('3 2 76\n44 5 93\n') == 'NO\n'
    assert solve('5 2 9\n3 8 9 14 20\n') == 'YES\n'
    assert solve('8 2 3\n1 2 3 4 10 11 12 13\n') == 'YES\n'
    assert solve('10 3 3\n1 1 2 4 5 6 9 10 11 12\n') == 'YES\n'
    assert solve('7 3 3\n1 1 3 4 4 4 7\n') == 'YES\n'
    assert solve('8 3 6\n1 2 3 3 4 7 11 11\n') == 'YES\n'
    assert solve('12 3 2\n1 2 3 9 10 11 12 13 14 15 15 15\n') == 'YES\n'
    assert solve('7 3 3\n1 2 3 4 4 5 5\n') == 'YES\n'
    assert solve('9 3 3\n1 2 3 4 5 6 7 8 9\n') == 'YES\n'
    assert solve('5 2 3\n5 7 7 7 10\n') == 'YES\n'
    assert solve('5 2 7\n1 3 4 5 10\n') == 'YES\n'
    assert solve('16 2 2\n3 3 3 4 5 6 7 9 33 33 33 32 31 30 29 27\n') == 'YES\n'
    assert solve('6 3 3\n1 2 3 4 5 6\n') == 'YES\n'
    assert solve('3 2 15\n1 18 19\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
