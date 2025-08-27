import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 3 3\n1 10 2\n2 1 1\n') == 'Yes\nNo\nYes\n'
    assert solve('1\n109 107 7856743\n') == 'No\n'
    assert solve('1\n249342 9240924 10319492\n') == 'No\n'
    assert solve('1\n10123 1854 1\n') == 'No\n'
    assert solve('6\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n') == 'Yes\nYes\nYes\nYes\nYes\nYes\n'
    assert solve('11\n1000000000 500000000 500000000\n1000000000 500000000 499999999\n1000000000 499999999 499999999\n500000000 1000000000 500000000\n500000000 1000000000 499999999\n499999999 1000000000 499999999\n500000000 500000000 1000000000\n500000000 499999999 1000000000\n499999999 499999999 1000000000\n1000000000 1 1\n1 1000000000 1\n') == 'Yes\nYes\nNo\nYes\nYes\nNo\nYes\nYes\nNo\nNo\nNo\n'
    assert solve('1\n109 107 7856741\n') == 'No\n'
    assert solve('23\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n1 3 1\n') == 'Yes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\n'
    print('OK')

if __name__ == '__main__':
    main()
