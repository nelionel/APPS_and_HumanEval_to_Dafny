import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 4\n1 2 3\n1 1 2\n\n2 6\n1 4\n2 5\n\n4 4\n1 2 3 4\n1 2 3 4\n\n1 5\n5\n5\n') == 'Yes\nYes\nNo\nNo\n'
    assert solve('1\n1 1\n1\n1\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
