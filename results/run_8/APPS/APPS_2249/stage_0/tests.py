import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 5 4 1 3\n') == '9\n'
    assert solve('7\n1 2 1 1 1 3 2\n') == '7\n'
    assert solve('10\n2 2 4 4 3 1 1 2 3 2\n') == '14\n'
    assert solve('15\n1 2 2 1 2 4 2 1 1 6 6 4 2 5 4\n') == '20\n'
    assert solve('1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
