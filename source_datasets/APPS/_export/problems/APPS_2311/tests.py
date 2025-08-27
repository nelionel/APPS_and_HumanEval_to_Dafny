import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2\n1 0 1\n1 1 1\n') == '4\n'
    assert solve('3 5 4\n1 1 1\n1 1 1 1 1\n') == '14\n'
    assert solve('1 1 1\n1\n1\n') == '1\n'
    assert solve('50 50 6\n1 0 0 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 0 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 0 1 1 1 0 1\n1 1 0 1 0 1 1 0 1 1 1 1 1 1 0 1 1 0 1 0 0 1 1 1 1 0 0 1 0 1 1 1 0 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 0\n') == '2153\n'
    print('OK')

if __name__ == '__main__':
    main()
