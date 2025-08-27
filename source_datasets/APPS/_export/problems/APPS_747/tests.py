import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n0 2 4\n1 3 1\n0 8 3\n0 20 10\n1 5 5\n') == '4\n'
    assert solve('5 2\n1 15 2\n1 11 2\n0 17 2\n0 16 1\n1 18 2\n') == '0\n'
    assert solve('6 2\n1 17 3\n1 6 1\n0 4 2\n1 10 1\n1 7 3\n1 5 1\n') == '0\n'
    assert solve('7 2\n1 14 1\n1 9 2\n0 6 3\n0 20 2\n0 4 2\n0 3 1\n0 9 2\n') == '0\n'
    assert solve('8 2\n0 20 3\n1 5 2\n1 4 1\n1 7 1\n0 1 3\n1 5 3\n1 7 2\n1 3 1\n') == '2\n'
    assert solve('9 2\n0 1 1\n1 8 2\n1 11 1\n0 9 1\n1 18 2\n1 7 3\n1 8 3\n0 16 1\n0 12 2\n') == '1\n'
    assert solve('10 2\n0 2 3\n1 5 2\n0 7 3\n1 15 2\n0 14 3\n1 19 1\n1 5 3\n0 2 2\n0 10 2\n0 10 3\n') == '9\n'
    assert solve('2 1\n0 1 1\n1 2 1\n') == '2\n'
    assert solve('2 1\n1 1 1\n0 2 1\n') == '2\n'
    assert solve('2 1\n0 1 1\n0 2 1\n') == '1\n'
    assert solve('2 1\n1 1 1\n1 2 1\n') == '1\n'
    assert solve('2 1\n0 1 1\n1 3 1\n') == '1\n'
    assert solve('2 1\n1 1 1\n0 3 1\n') == '1\n'
    assert solve('1 1\n1 2 1\n') == '0\n'
    assert solve('3 4\n1 1 2\n1 4 100\n0 104 1\n') == '3\n'
    assert solve('3 4\n1 1 100\n1 4 2\n0 104 1\n') == '3\n'
    assert solve('3 100\n0 1 1\n1 1 1\n1 1 1\n') == '3\n'
    assert solve('4 20\n0 10 10\n0 20 50\n1 40 1\n1 40 1\n') == '4\n'
    assert solve('4 2\n0 1 1\n0 2 3\n1 4 1\n1 5 1\n') == '4\n'
    assert solve('3 10\n0 9 1\n0 10 10\n1 20 1\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
