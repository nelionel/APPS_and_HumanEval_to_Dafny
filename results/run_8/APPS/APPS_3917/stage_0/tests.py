import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 0 0 -1\n') == '1\n'
    assert solve('2\n1 -1\n') == '2\n'
    assert solve('100\n-57 -64 83 76 80 27 60 76 -80 -56 52 72 -17 92 -96 87 41 -88 94 89 12 42 36 34 -100 -43 -42 62 3 87 -69 -6 -27 -59 -7 5 -90 -23 63 -87 -60 -92 -40 54 -16 -47 67 -64 10 33 -19 53 -7 -62 16 -74 -36 4 -75 -55 92 3 -22 43 -30 48 -27 88 -58 41 36 8 -40 -30 -18 16 22 -66 -91 -46 48 -60 -45 -89 37 -76 52 81 81 15 1 -43 -45 -19 9 -75 -75 -63 41 29\n') == '2\n'
    assert solve('100\n-1 -3 -3 0 -1 -1 -1 1 2 1 0 -1 -2 0 -2 -2 3 -2 -1 -2 2 -2 -2 3 0 2 3 -1 2 -1 -2 2 -3 2 1 0 -1 1 3 -1 0 2 -3 -2 2 2 3 -2 2 3 0 -3 -2 1 -1 0 3 0 2 0 1 1 0 -3 1 -3 3 0 -1 -3 3 3 1 -2 2 -2 -3 -1 -2 2 -1 0 2 1 2 -1 2 3 -2 -1 0 -3 0 -1 3 2 -2 2 3 0\n') == '1\n'
    assert solve('4\n200 100 -200 100\n') == '9\n'
    assert solve('2\n3 -9\n') == '82\n'
    assert solve('3\n0 -10 10\n') == '4\n'
    assert solve('2\n10000 10000\n') == '100000001\n'
    assert solve('2\n5 5\n') == '26\n'
    assert solve('3\n10 10 -10\n') == '4\n'
    assert solve('6\n10000 10000 10000 10000 10000 6904\n') == '47665217\n'
    assert solve('3\n0 10000 -10000\n') == '4\n'
    assert solve('3\n0 2 3\n') == '5\n'
    assert solve('2\n0 1\n') == '2\n'
    assert solve('5\n5865 6072 -4563 5913 -7926\n') == '254032\n'
    assert solve('2\n1 10000\n') == '100000001\n'
    assert solve('5\n10 11 12 13 -40\n') == '32\n'
    assert solve('21\n10 10 10 10 10 10 10 10 10 10 -95 10 10 10 10 10 10 10 10 10 10\n') == '101\n'
    assert solve('5\n0 4 10 -5 -5\n') == '9\n'
    assert solve('2\n0 10000\n') == '100000001\n'
    print('OK')

if __name__ == '__main__':
    main()
