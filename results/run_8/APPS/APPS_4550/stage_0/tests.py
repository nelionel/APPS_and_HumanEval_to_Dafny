import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 30 20\n') == 'Yes\n'
    assert solve('30 30 100\n') == 'No\n'
    assert solve('56 25 31\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
