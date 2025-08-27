import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n1 8 3 11 4 9 2 7\n') == '3\n'
    assert solve('7\n3 1 7 11 9 2 12\n') == '2\n'
    assert solve('2\n100000 99999\n') == '1\n'
    assert solve('20\n43 48 38 34 23 18 8 22 12 7 47 1 13 20 3 15 49 6 10 26\n') == '5\n'
    assert solve('6\n99997 99995 100000 99992 99994 99999\n') == '2\n'
    assert solve('5\n99905 99931 99902 99909 99984\n') == '1\n'
    assert solve('2\n2 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
