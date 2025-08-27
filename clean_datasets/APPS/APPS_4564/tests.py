import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('uncopyrightable\n') == 'yes\n'
    assert solve('different\n') == 'no\n'
    assert solve('no\n') == 'yes\n'
    print('OK')

if __name__ == '__main__':
    main()
