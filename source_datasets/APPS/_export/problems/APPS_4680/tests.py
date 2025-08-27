import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 5 7\n') == 'YES\n'
    assert solve('7 7 5\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
