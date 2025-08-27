import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nWEEWW\n') == '1\n'
    assert solve('12\nWEWEWEEEWWWE\n') == '4\n'
    assert solve('8\nWWWWWEEE\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
