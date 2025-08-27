import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2\n1 2\n2 1\n3\n1 2 3\n1 2 3\n3\n1 2 4\n1 3 4\n4\n1 2 3 2\n3 1 2 2\n3\n1 2 3\n1 3 2\n') == 'Yes\nYes\nNo\nYes\nNo\n'
    assert solve('1\n1\n1\n1\n') == 'Yes\n'
    assert solve('2\n2\n2 1\n1 2\n2\n2 1\n2 1\n') == 'Yes\nYes\n'
    assert solve('6\n3\n3 2 1\n1 2 3\n3\n3 2 1\n1 3 2\n3\n3 2 1\n2 1 3\n3\n3 2 1\n2 3 1\n3\n3 2 1\n3 1 2\n3\n3 2 1\n3 2 1\n') == 'Yes\nNo\nNo\nNo\nNo\nYes\n'
    assert solve('24\n4\n1 2 3 4\n1 2 3 4\n4\n1 2 3 4\n1 2 4 3\n4\n1 2 3 4\n1 3 2 4\n4\n1 2 3 4\n1 3 4 2\n4\n1 2 3 4\n1 4 2 3\n4\n1 2 3 4\n1 4 3 2\n4\n1 2 3 4\n2 1 3 4\n4\n1 2 3 4\n2 1 4 3\n4\n1 2 3 4\n2 3 1 4\n4\n1 2 3 4\n2 3 4 1\n4\n1 2 3 4\n2 4 1 3\n4\n1 2 3 4\n2 4 3 1\n4\n1 2 3 4\n3 1 2 4\n4\n1 2 3 4\n3 1 4 2\n4\n1 2 3 4\n3 2 1 4\n4\n1 2 3 4\n3 2 4 1\n4\n1 2 3 4\n3 4 1 2\n4\n1 2 3 4\n3 4 2 1\n4\n1 2 3 4\n4 1 2 3\n4\n1 2 3 4\n4 1 3 2\n4\n1 2 3 4\n4 2 1 3\n4\n1 2 3 4\n4 2 3 1\n4\n1 2 3 4\n4 3 1 2\n4\n1 2 3 4\n4 3 2 1\n') == 'Yes\nNo\nYes\nNo\nNo\nNo\nNo\nYes\nNo\nNo\nYes\nNo\nNo\nYes\nNo\nNo\nYes\nNo\nNo\nNo\nNo\nYes\nNo\nYes\n'
    print('OK')

if __name__ == '__main__':
    main()
