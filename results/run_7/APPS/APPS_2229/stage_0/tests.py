import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 3 5 4 13\n') == '2 3 5 7 11 '
    assert solve('3\n10 3 7\n') == '10 3 7 '
    assert solve('5\n7 10 2 5 5\n') == '7 10 3 11 13 '
    assert solve('7\n20 9 7 6 7 9 15\n') == '20 9 7 11 13 17 19 '
    assert solve('10\n5 3 2 2 3 3 3 4 2 5\n') == '5 3 2 7 11 13 17 19 23 29 '
    assert solve('3\n3 18 2\n') == '3 19 2 '
    print('OK')

if __name__ == '__main__':
    main()
