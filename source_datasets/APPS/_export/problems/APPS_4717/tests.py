import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 7\n') == 'B\n'
    assert solve('1 999 1000\n') == 'A\n'
    print('OK')

if __name__ == '__main__':
    main()
