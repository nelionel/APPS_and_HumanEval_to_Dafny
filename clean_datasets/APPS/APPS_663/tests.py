import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 0 0 0 4\n') == '1\n'
    assert solve('1 1 1 4 4\n') == '3\n'
    assert solve('4 5 6 5 6\n') == '0\n'
    assert solve('10 20 0 40 0\n') == '1\n'
    assert solve('9 20 0 40 0\n') == '2\n'
    assert solve('5 -1 -6 -5 1\n') == '1\n'
    assert solve('99125 26876 -21414 14176 17443\n') == '1\n'
    assert solve('8066 7339 19155 -90534 -60666\n') == '8\n'
    assert solve('100000 -100000 -100000 100000 100000\n') == '2\n'
    assert solve('10 20 0 41 0\n') == '2\n'
    assert solve('25 -64 -6 -56 64\n') == '2\n'
    assert solve('125 455 450 439 721\n') == '2\n'
    assert solve('5 6 3 7 2\n') == '1\n'
    assert solve('24 130 14786 3147 2140\n') == '271\n'
    assert solve('125 -363 176 93 330\n') == '2\n'
    assert solve('1 14 30 30 14\n') == '12\n'
    assert solve('25 96 13 7 2\n') == '2\n'
    assert solve('4 100000 -100000 100000 -100000\n') == '0\n'
    assert solve('1 3 4 2 5\n') == '1\n'
    assert solve('1 -3 3 2 6\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
