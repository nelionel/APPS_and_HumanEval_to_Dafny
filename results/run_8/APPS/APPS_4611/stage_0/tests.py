import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 1 2\n6 1 1\n') == 'Yes\n'
    assert solve('1\n2 100 100\n') == 'No\n'
    assert solve('2\n5 1 1\n100 1 1\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
