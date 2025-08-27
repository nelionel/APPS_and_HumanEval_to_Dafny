import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '1\n'
    assert solve('5\n2 2 2 3 3\n') == '2\n'
    assert solve('3\n2 3 3\n') == '1\n'
    assert solve('3\n1 2 2\n') == '1\n'
    assert solve('30\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30\n') == '15\n'
    assert solve('1\n11\n') == '0\n'
    assert solve('5\n3 3 1 2 2\n') == '2\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('5\n1 2 2 2 2\n') == '1\n'
    assert solve('10\n10 3 3 1 6 2 1 10 6 6\n') == '4\n'
    assert solve('10\n6 4 7 8 2 10 2 7 9 7\n') == '4\n'
    assert solve('1\n1000000000\n') == '0\n'
    assert solve('10\n5 3 6 4 7 10 4 4 5 5\n') == '5\n'
    assert solve('10\n1 3 5 3 7 2 10 1 2 2\n') == '4\n'
    assert solve('10\n4 3 9 5 7 4 9 5 10 2\n') == '4\n'
    assert solve('8\n1 1 3 4 4 4 5 5\n') == '3\n'
    assert solve('6\n1 1 3 2 2 4\n') == '3\n'
    assert solve('10\n3 5 3 2 9 5 7 7 9 10\n') == '2\n'
    assert solve('1\n5\n') == '0\n'
    assert solve('10\n4 3 9 1 10 8 10 4 4 5\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
