import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4 2 3 1\n') == 'Yes\n'
    assert solve('2\n1 2 3 1\n') == 'Yes\n'
    assert solve('1\n1 1\n') == 'No\n'
    assert solve('5\n4 3 5 3 1 2 7 8 7 4 6 3 7 2 3 6 2 7 3 2 6 7 3 4 6 7 3 4 2 5 2 3\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
