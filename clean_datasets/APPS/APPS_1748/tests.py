import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 10 5\n5 7 2\n') == '5 12 4\n'
    assert solve('5\n30 25 20 15 10\n9 10 12 4 13\n') == '9 20 35 11 25\n'
    assert solve('4\n0 0 0 0\n1 2 3 4\n') == '0 0 0 0\n'
    assert solve('10\n11 39 16 34 25 3 12 11 31 16\n10 0 4 9 8 9 7 8 9 2\n') == '10 0 9 27 27 30 28 17 12 4\n'
    assert solve('10\n20 35 4 0 6 29 4 9 17 10\n0 9 4 7 5 1 4 3 9 4\n') == '0 18 12 14 10 3 12 9 26 12\n'
    assert solve('1\n4\n5\n') == '4\n'
    assert solve('1\n5\n4\n') == '4\n'
    assert solve('1\n5\n5\n') == '5\n'
    assert solve('2\n9 3\n8 2\n') == '8 3\n'
    assert solve('2\n9 3\n4 4\n') == '4 7\n'
    assert solve('2\n9 3\n10 2\n') == '9 2\n'
    assert solve('13\n1 1 1 1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1 1 1 1 1 1 1 1 1 1 1 1 1\n'
    print('OK')

if __name__ == '__main__':
    main()
