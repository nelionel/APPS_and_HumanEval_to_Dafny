import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 6\n1 4 3\n') == '1\n'
    assert solve('5 400\n3 1 4 1 5\n') == '5\n'
    assert solve('6 20\n10 4 3 10 25 2\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
