import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 7 9 3\n') == 'Yes\n'
    assert solve('100 10 1 2\n') == 'No\n'
    assert solve('10 10 10 1\n') == 'Yes\n'
    assert solve('1 100 2 10\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
