import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n3 2 1\n') == '3 2 1 5 4 '
    assert solve('5 3\n2 3 1\n') == '-1\n'
    assert solve('5 1\n3\n') == '3 2 1 5 4 '
    assert solve('5 2\n3 4\n') == '-1\n'
    assert solve('20 19\n2 18 19 11 9 20 15 1 8 14 4 6 5 12 17 16 7 13 3\n') == '-1\n'
    assert solve('10 1\n6\n') == '6 5 4 3 2 1 10 9 8 7 '
    assert solve('20 18\n8 14 18 10 1 3 7 15 2 12 17 19 5 4 11 13 20 16\n') == '-1\n'
    assert solve('10 2\n3 7\n') == '-1\n'
    assert solve('100000 3\n43791 91790 34124\n') == '-1\n'
    assert solve('20 17\n9 11 19 4 8 16 13 3 1 6 18 2 20 10 17 7 5\n') == '-1\n'
    assert solve('10 3\n2 10 3\n') == '-1\n'
    assert solve('100000 4\n8269 53984 47865 42245\n') == '-1\n'
    assert solve('20 16\n8 1 5 11 15 14 7 20 16 9 12 13 18 4 6 10\n') == '-1\n'
    assert solve('10 4\n2 4 1 10\n') == '-1\n'
    assert solve('100000 5\n82211 48488 99853 11566 42120\n') == '-1\n'
    assert solve('20 15\n6 7 14 13 8 4 15 2 11 9 12 16 5 1 20\n') == '-1\n'
    assert solve('10 5\n2 10 5 8 4\n') == '-1\n'
    assert solve('100000 6\n98217 55264 24242 71840 2627 67839\n') == '-1\n'
    assert solve('20 14\n10 15 4 3 1 5 11 12 13 14 6 2 19 20\n') == '-1\n'
    assert solve('10 6\n4 5 2 1 6 3\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
