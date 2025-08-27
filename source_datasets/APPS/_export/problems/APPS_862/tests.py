import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 3 2 0\n') == '3\n'
    assert solve('2\n10 10\n') == '1\n'
    assert solve('6\n5 2 6 5 7 4\n') == '6\n'
    assert solve('2\n483544186 940350702\n') == '1\n'
    assert solve('10\n3 3 3 5 6 9 3 1 7 3\n') == '7\n'
    assert solve('10\n0 8 45 88 48 68 28 55 17 24\n') == '1\n'
    assert solve('100\n8 8 9 10 6 8 2 4 2 2 10 6 6 10 10 2 3 5 1 2 10 4 2 0 9 4 9 3 0 6 3 2 3 10 10 6 4 6 4 4 2 5 1 4 1 1 9 8 9 5 3 5 5 4 5 5 6 5 3 3 7 2 0 10 9 7 7 3 5 1 0 9 6 3 1 3 4 4 3 6 3 2 1 4 10 2 3 4 4 3 6 7 6 2 1 7 0 6 8 10\n') == '7\n'
    assert solve('10\n5 6 7 8 9 10 11 12 13 14\n') == '1\n'
    assert solve('10\n15 14 13 12 11 10 9 8 7 6\n') == '9\n'
    assert solve('2\n1000000000 1000000000\n') == '1\n'
    assert solve('3\n3 3 1\n') == '3\n'
    assert solve('10\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '1\n'
    assert solve('3\n15 8 9\n') == '2\n'
    assert solve('3\n5 5 5\n') == '3\n'
    assert solve('3\n41 5 6\n') == '2\n'
    assert solve('2\n999999999 1000000000\n') == '1\n'
    assert solve('2\n0 1\n') == '1\n'
    assert solve('3\n3 2 3\n') == '1\n'
    assert solve('3\n8 5 8\n') == '2\n'
    assert solve('4\n5 2 3 4\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
