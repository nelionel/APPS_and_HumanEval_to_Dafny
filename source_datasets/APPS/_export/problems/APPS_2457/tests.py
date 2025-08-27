import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n7 20 3 101 18\n11 11 10 234 2\n8 9 7 250 122\n19 41 21 321 10\n3 10 8 6 1\n') == 'Yes\nNo\nYes\nNo\nYes\n'
    assert solve('1\n9 2 1 16 0\n') == 'Yes\n'
    assert solve('1\n244 15 12 853 57\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
