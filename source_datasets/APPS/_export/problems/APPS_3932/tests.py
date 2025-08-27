import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 1 4\n') == 'YES'
    assert solve('5\n1 1 5 2 1\n') == 'NO'
    assert solve('13\n1 1 1 1 1 1 1 1 1 4 4 4 13\n') == 'YES'
    assert solve('4\n1 1 1 3\n') == 'NO'
    assert solve('24\n1 1 1 1 1 1 1 1 1 1 1 1 24 1 1 1 1 1 1 1 1 1 1 1\n') == 'YES'
    assert solve('24\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24\n') == 'NO'
    assert solve('10\n1 1 1 1 7 1 1 1 4 10\n') == 'YES'
    assert solve('24\n1 1 3 1 1 10 2 9 13 1 8 1 4 1 3 24 1 1 1 1 4 1 3 1\n') == 'NO'
    assert solve('24\n2 3 20 1 4 9 1 3 1 2 1 3 1 2 1 1 1 2 1 2 4 24 2 1\n') == 'NO'
    assert solve('24\n8 5 3 1 1 5 10 1 1 1 1 5 1 2 7 3 4 1 1 24 1 1 2 8\n') == 'NO'
    assert solve('24\n1 1 1 3 4 1 24 1 1 3 1 1 1 5 14 2 17 1 2 2 5 1 1 6\n') == 'NO'
    assert solve('1\n1\n') == 'YES'
    assert solve('17\n6 1 1 1 3 1 1 17 6 1 4 1 1 1 3 1 1\n') == 'YES'
    assert solve('23\n1 1 1 1 3 7 3 1 1 1 3 7 1 3 1 15 1 3 7 3 23 1 1\n') == 'YES'
    assert solve('24\n1 24 1 1 1 3 8 1 1 3 1 1 6 1 1 1 1 3 5 1 3 7 13 1\n') == 'YES'
    assert solve('16\n1 1 1 1 1 1 1 1 1 1 1 1 16 1 1 1\n') == 'YES'
    assert solve('21\n1 1 1 6 1 1 13 21 1 1 3 1 8 1 19 3 3 1 1 1 1\n') == 'YES'
    assert solve('22\n1 1 1 6 1 1 13 21 1 1 2 1 8 1 19 3 3 1 1 1 1 2\n') == 'NO'
    assert solve('19\n9 7 1 8 1 1 1 13 1 1 3 3 19 1 1 1 1 1 1\n') == 'NO'
    assert solve('18\n6 1 1 3 1 1 1 1 1 1 4 1 8 1 1 18 1 5\n') == 'YES'
    print('OK')

if __name__ == '__main__':
    main()
