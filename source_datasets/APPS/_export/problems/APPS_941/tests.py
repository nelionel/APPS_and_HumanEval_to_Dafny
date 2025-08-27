import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13 3\n3 2 7\n') == 'even\n'
    assert solve('10 9\n1 2 3 4 5 6 7 8 9\n') == 'odd\n'
    assert solve('99 5\n32 92 85 74 4\n') == 'odd\n'
    assert solve('2 2\n1 0\n') == 'even\n'
    assert solve('3 1\n0\n') == 'even\n'
    assert solve('9 2\n5 8\n') == 'odd\n'
    assert solve('6 1\n0\n') == 'even\n'
    assert solve('2 1\n1\n') == 'odd\n'
    assert solve('8 2\n6 5\n') == 'odd\n'
    assert solve('3 1\n2\n') == 'even\n'
    assert solve('5 2\n3 1\n') == 'even\n'
    assert solve('7 1\n3\n') == 'odd\n'
    assert solve('99 30\n40 94 0 47 48 1 54 26 90 74 95 86 76 45 97 30 18 89 63 50 17 0 41 51 54 83 58 75 78 63\n') == 'odd\n'
    assert solve('82 30\n21 18 58 25 75 14 50 10 55 80 64 75 81 64 3 53 53 49 78 63 19 19 13 19 21 38 1 65 26 11\n') == 'odd\n'
    assert solve('100 30\n9 87 22 59 21 36 64 36 47 60 14 15 31 39 37 26 5 1 94 24 72 53 47 46 26 92 9 51 19 51\n') == 'odd\n'
    assert solve('65 11\n7 63 63 63 63 63 63 63 63 63 63\n') == 'odd\n'
    assert solve('3 100\n1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'odd\n'
    assert solve('99 10\n97 97 97 97 97 97 97 97 97 97\n') == 'even\n'
    assert solve('99 10\n97 2 2 2 2 2 2 2 2 2\n') == 'odd\n'
    assert solve('97 100\n93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93 93\n') == 'even\n'
    print('OK')

if __name__ == '__main__':
    main()
