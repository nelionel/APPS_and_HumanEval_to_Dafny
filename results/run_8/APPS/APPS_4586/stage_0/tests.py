import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1118\n') == 'Yes\n'
    assert solve('7777\n') == 'Yes\n'
    assert solve('1234\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
