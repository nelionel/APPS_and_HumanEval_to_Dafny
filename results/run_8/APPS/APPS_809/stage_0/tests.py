import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 3 2\n') == 'GBGBG\n'
    assert solve('7 2 2 5\n') == 'BBGBBGB\n'
    assert solve('4 3 4 0\n') == 'NO\n'
    assert solve('2 2 0 2\n') == 'BB\n'
    assert solve('3 2 0 3\n') == 'NO\n'
    assert solve('1 1 0 1\n') == 'B\n'
    assert solve('1 1 1 0\n') == 'G\n'
    assert solve('11 2 3 8\n') == 'BBGBBGBBGBB\n'
    assert solve('2 2 2 0\n') == 'GG\n'
    assert solve('2 2 1 1\n') == 'GB\n'
    assert solve('3 2 2 1\n') == 'GGB\n'
    assert solve('3 2 1 2\n') == 'BBG\n'
    assert solve('5 1 4 1\n') == 'NO\n'
    assert solve('10 1 7 3\n') == 'NO\n'
    assert solve('20 1 5 15\n') == 'NO\n'
    assert solve('6 1 3 3\n') == 'GBGBGB\n'
    assert solve('9 2 3 6\n') == 'BBGBBGBBG\n'
    assert solve('9 1 6 3\n') == 'NO\n'
    assert solve('10 1 4 6\n') == 'NO\n'
    assert solve('10 1 3 7\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
