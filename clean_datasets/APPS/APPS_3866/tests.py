import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '1 4 3 2 0\n1 0 2 4 3\n2 4 0 1 3\n'
    assert solve('2\n') == '-1\n'
    assert solve('8\n') == '-1\n'
    assert solve('9\n') == '0 1 2 3 4 5 6 7 8 \n0 1 2 3 4 5 6 7 8 \n0 2 4 6 8 1 3 5 7 \n'
    assert solve('2\n') == '-1\n'
    assert solve('6\n') == '-1\n'
    assert solve('72\n') == '-1\n'
    assert solve('1\n') == '0 \n0 \n0 \n'
    assert solve('23\n') == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 \n0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 \n0 2 4 6 8 10 12 14 16 18 20 22 1 3 5 7 9 11 13 15 17 19 21 \n'
    assert solve('52\n') == '-1\n'
    assert solve('32\n') == '-1\n'
    assert solve('25\n') == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 \n0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 \n0 2 4 6 8 10 12 14 16 18 20 22 24 1 3 5 7 9 11 13 15 17 19 21 23 \n'
    assert solve('54\n') == '-1\n'
    assert solve('20\n') == '-1\n'
    assert solve('34\n') == '-1\n'
    assert solve('23\n') == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 \n0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 \n0 2 4 6 8 10 12 14 16 18 20 22 1 3 5 7 9 11 13 15 17 19 21 \n'
    assert solve('41904\n') == '-1\n'
    assert solve('46684\n') == '-1\n'
    assert solve('72598\n') == '-1\n'
    assert solve('74320\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
