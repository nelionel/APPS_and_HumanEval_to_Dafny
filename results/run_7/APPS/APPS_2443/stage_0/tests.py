import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 5\n') == '5\n1 2 4 3 0\n'
    assert solve('3 10\n2 9 1\n') == '6\n3 9 2 9 8 0\n'
    assert solve('0 1\n') == '1\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
