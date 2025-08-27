import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5 1 1\n') == '5 1 2\n'
    assert solve('1\n1000000000\n') == '1000000000\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n') == '1 2 3 4 5 6 7 8 9 10\n'
    assert solve('10\n1 10 1 10 1 1 7 8 6 7\n') == '1 10 2 11 3 4 7 9 6 8\n'
    assert solve('10\n20 19 12 1 12 15 2 12 6 10\n') == '20 19 12 1 13 15 2 14 6 10\n'
    assert solve('10\n4 5 10 5 2 14 15 6 10 6\n') == '4 5 10 6 2 14 15 7 11 8\n'
    print('OK')

if __name__ == '__main__':
    main()
