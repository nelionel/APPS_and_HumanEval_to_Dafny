import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 2 3 4 5\n') == '12\n'
    assert solve('15 14\n50 26 27 21 41 7 42 35 7 5 5 36 39 1 45\n') == '386\n'
    print('OK')

if __name__ == '__main__':
    main()
