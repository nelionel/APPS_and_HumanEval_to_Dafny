import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 5 1\n') == 'YES\n'
    assert solve('2 2 1\n') == 'NO\n'
    assert solve('1 100 97\n') == 'YES\n'
    assert solve('40 98 58\n') == 'YES\n'
    assert solve('77 42 36\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
