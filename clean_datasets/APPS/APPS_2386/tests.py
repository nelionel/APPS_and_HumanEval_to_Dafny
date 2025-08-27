import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 2 3 5 5\n') == '2\n'
    assert solve('9\n1 2 3 4 5 6 7 8 9\n') == '0\n'
    assert solve('6\n6 5 4 3 2 1\n') == '18\n'
    assert solve('7\n1 1 1 1 2 3 4\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
