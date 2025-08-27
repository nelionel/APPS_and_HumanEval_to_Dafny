import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('29\n') == 'Yes\n'
    assert solve('72\n') == 'No\n'
    assert solve('91\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
