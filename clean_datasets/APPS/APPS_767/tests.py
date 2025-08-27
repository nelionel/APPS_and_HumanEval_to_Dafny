import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 3 3 7\n') == '2\n'
    assert solve('5 5\n10 9 5 8 7\n') == '1\n'
    assert solve('3 2\n1 4 7\n') == '1\n'
    assert solve('6 4\n17 13 16 12 15 11\n') == '3\n'
    assert solve('6 5\n17 13 16 12 15 11\n') == '2\n'
    assert solve('2 1\n2 2\n') == '0\n'
    assert solve('14 16\n27 37 50 11 16 42 45 43 31 42 40 29 42 32\n') == '5\n'
    assert solve('10 1\n3 1 3 4 5 3 2 4 1 4\n') == '5\n'
    assert solve('12 15\n12 17 28 14 32 40 33 18 28 10 40 50\n') == '6\n'
    assert solve('5 1\n5 4 3 2 4\n') == '2\n'
    assert solve('4 2\n1 3 3 4\n') == '1\n'
    assert solve('9 4\n8 10 5 1 10 8 6 1 6\n') == '4\n'
    assert solve('10 2\n5 1 3 2 3 1 3 4 3 5\n') == '5\n'
    assert solve('4 1\n1 2 2 2\n') == '1\n'
    assert solve('8 5\n6 8 10 7 7 1 8 10\n') == '1\n'
    assert solve('18 13\n45 28 33 49 50 12 26 34 47 50 34 17 37 11 35 46 13 21\n') == '9\n'
    assert solve('8 6\n2 3 10 16 18 15 15 10\n') == '4\n'
    assert solve('2 2\n5 4\n') == '0\n'
    assert solve('10 1\n4 4 3 4 1 5 5 4 4 1\n') == '5\n'
    assert solve('3 2\n5 5 5\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
