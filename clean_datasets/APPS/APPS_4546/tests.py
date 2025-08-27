import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4 6\n') == 'YES\n'
    assert solve('2 5 6\n') == 'NO\n'
    assert solve('3 2 1\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
