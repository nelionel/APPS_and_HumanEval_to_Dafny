import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n2 2 1 2\n0 100 0 1\n12 13 25 1\n27 83 14 25\n0 0 1 0\n1000000000000000000 1000000000000000000 1000000000000000000 1000000000000000000\n') == 'Yes\nNo\nNo\nYes\nNo\nYes\n'
    assert solve('1\n0 0 0 1\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
