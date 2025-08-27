import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 2\n') == 'YES\n'
    assert solve('2 3 4\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
