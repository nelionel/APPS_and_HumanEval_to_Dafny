import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 8 7 1\n') == 'Left\n'
    assert solve('3 4 5 2\n') == 'Balanced\n'
    assert solve('1 7 6 4\n') == 'Right\n'
    print('OK')

if __name__ == '__main__':
    main()
