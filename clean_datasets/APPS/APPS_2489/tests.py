import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n24 11 8 3 16\n') == '3\n'
    assert solve('4\n5 5 5 5\n') == '0\n'
    assert solve('10\n33 18 45 28 8 19 89 86 2 4\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
