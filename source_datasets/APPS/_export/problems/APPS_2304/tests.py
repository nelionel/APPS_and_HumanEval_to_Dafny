import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 2 1\n2 3 1\n1 3 2\n') == 'Yes\n'
    assert solve('3 3\n1 2 1\n2 3 1\n1 3 5\n') == 'No\n'
    assert solve('4 3\n2 1 1\n2 3 5\n3 4 2\n') == 'Yes\n'
    assert solve('10 3\n8 7 100\n7 9 100\n9 8 100\n') == 'No\n'
    assert solve('100 0\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
