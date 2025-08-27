import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('50 100 120\n') == 'Yes\n'
    assert solve('500 100 1000\n') == 'No\n'
    assert solve('19 123 143\n') == 'No\n'
    assert solve('19 123 142\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
