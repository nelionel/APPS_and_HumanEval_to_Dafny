import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 1 2 5 3\n') == '2\n'
    assert solve('4\n4 1 3 2\n') == '2\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('2\n1 2\n') == '0\n'
    assert solve('2\n2 1\n') == '1\n'
    assert solve('6\n5 3 6 1 4 2\n') == '4\n'
    assert solve('7\n1 2 3 6 7 4 5\n') == '2\n'
    assert solve('8\n6 2 1 8 5 7 3 4\n') == '5\n'
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('3\n1 3 2\n') == '1\n'
    assert solve('3\n2 1 3\n') == '1\n'
    assert solve('3\n2 3 1\n') == '1\n'
    assert solve('3\n3 1 2\n') == '1\n'
    assert solve('3\n3 2 1\n') == '2\n'
    assert solve('7\n1 3 5 7 2 4 6\n') == '5\n'
    assert solve('7\n1 5 2 6 3 7 4\n') == '3\n'
    assert solve('5\n1 4 2 3 5\n') == '2\n'
    assert solve('9\n1 6 4 5 9 8 7 3 2\n') == '7\n'
    assert solve('10\n5 1 6 2 8 3 4 10 9 7\n') == '6\n'
    assert solve('50\n39 8 41 9 45 1 5 18 38 31 28 7 12 49 33 19 26 6 42 13 37 27 2 21 20 22 14 16 48 47 32 50 25 17 35 24 36 4 29 15 43 10 11 30 40 46 3 23 44 34\n') == '46\n'
    print('OK')

if __name__ == '__main__':
    main()
