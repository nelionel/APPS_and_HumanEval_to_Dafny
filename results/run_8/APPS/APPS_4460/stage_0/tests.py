import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 2 3 4 5\n') == '1\n'
    assert solve('1 2 0 4 5\n') == '3\n'
    assert solve('1 0 3 4 5\n') == '2\n'
    assert solve('1 2 3 0 5\n') == '4\n'
    assert solve('1 2 3 4 0\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
