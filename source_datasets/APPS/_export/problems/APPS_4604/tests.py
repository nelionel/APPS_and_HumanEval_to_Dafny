import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 4 4 0 2\n') == '4\n'
    assert solve('7\n6 4 0 2 4 0 2\n') == '0\n'
    assert solve('8\n7 5 1 1 7 3 5 3\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
