import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1\n1 1\n1 -1\n-1 1\n-1 -1\n2 0\n') == '3\n'
    assert solve('5 2\n1 1\n1 -1\n-1 1\n-1 -1\n2 0\n') == '5\n'
    assert solve('1 1000000\n1000000 -1000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
