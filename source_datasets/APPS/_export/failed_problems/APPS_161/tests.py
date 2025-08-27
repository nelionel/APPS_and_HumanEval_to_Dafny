import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('39\n') == '4\n5 3 '
    assert solve('1\n') == '0\n'
    assert solve('7\n') == '0\n'
    assert solve('1000000\n') == '7\n14 6 9 15 '
    assert solve('524288\n') == '1\n19 '
    assert solve('524289\n') == '2\n19 '
    assert solve('524287\n') == '0\n'
    assert solve('699050\n') == '19\n1 2 4 6 8 10 12 14 16 18 '
    assert solve('349525\n') == '19\n0 1 3 5 7 9 11 13 15 17 '
    assert solve('2\n') == '1\n1 '
    assert solve('5\n') == '2\n2 '
    assert solve('6\n') == '1\n1 '
    assert solve('11\n') == '3\n0 2 '
    assert solve('13\n') == '2\n2 '
    assert solve('545860\n') == '11\n19 2 6 10 12 14 '
    assert solve('917503\n') == '3\n0 17 '
    assert solve('174762\n') == '17\n1 2 4 6 8 10 12 14 16 '
    assert solve('43690\n') == '15\n1 2 4 6 8 10 12 14 '
    assert solve('10922\n') == '13\n1 2 4 6 8 10 12 '
    assert solve('2730\n') == '11\n1 2 4 6 8 10 '
    print('OK')

if __name__ == '__main__':
    main()
