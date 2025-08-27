import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3 2 2 2\n0 0 -2 -2 2 2\n3 1 4 1\n0 0 -1 -1 1 1\n1 1 1 1\n1 1 1 1 1 1\n0 0 0 1\n0 0 0 0 0 1\n5 1 1 1\n0 0 -100 -100 0 100\n1 1 5 1\n0 0 -100 -100 100 0\n') == 'Yes\nNo\nNo\nYes\nYes\nYes\n'
    assert solve('1\n83 75 18 67\n-4233924 24412104 -4233956 24412104 -4233832 24412181\n') == 'Yes\n'
    assert solve('1\n0 0 1 1\n0 0 0 0 0 0\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
