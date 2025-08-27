import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 -3 1 0\n') == '4\n'
    assert solve('5\n3 -6 4 -5 7\n') == '0\n'
    assert solve('6\n-1 4 3 2 -5 4\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
