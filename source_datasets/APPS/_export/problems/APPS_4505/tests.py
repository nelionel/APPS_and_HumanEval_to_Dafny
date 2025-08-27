import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bac\n') == 'Yes\n'
    assert solve('bab\n') == 'No\n'
    assert solve('abc\n') == 'Yes\n'
    assert solve('aaa\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
