import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5 4\n') == 'YES\n'
    assert solve('2 2 6\n') == 'NO\n'
    assert solve('5 3 2\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
