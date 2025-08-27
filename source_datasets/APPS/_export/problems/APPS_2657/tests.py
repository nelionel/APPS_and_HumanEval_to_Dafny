import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n6 9 4 2 11\n') == '11 6\n'
    assert solve('2\n100 0\n') == '100 0\n'
    print('OK')

if __name__ == '__main__':
    main()
