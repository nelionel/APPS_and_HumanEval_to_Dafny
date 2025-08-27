import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1 2\n2 2 3\n') == '4\n'
    assert solve('1\n2\n5\n') == '-1\n'
    assert solve('10\n2 2 3 4 5 6 7 8 9 10\n2 2 3 4 5 6 7 8 9 10\n') == '96\n'
    assert solve('10\n1 2 3 4 5 6 7 8 9 10\n1 2 3 4 5 6 7 8 9 10\n') == '94\n'
    assert solve('3\n10000 10000 10000\n5000 5000 1\n') == '12499999\n'
    assert solve('2\n1 1\n2 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
