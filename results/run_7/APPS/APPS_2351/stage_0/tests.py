import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 3\n1 -1 1 -1 2\n') == '2\n'
    assert solve('6 3 2\n1 1 -1 -1 -1 -1\n') == '0\n'
    assert solve('10 42 7\n-1 -1 -1 -1 -1 -1 -1 -1 -1 -1\n') == '645711643\n'
    assert solve('1 100 1\n-1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
