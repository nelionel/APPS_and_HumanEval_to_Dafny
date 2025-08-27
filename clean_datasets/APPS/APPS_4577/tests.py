import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 2\n') == 'Yes\n'
    assert solve('6 5 4\n') == 'No\n'
    assert solve('2 2 2\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
