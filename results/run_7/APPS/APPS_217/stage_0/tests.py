import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 9 2 4\n') == '4\n'
    assert solve('6 10 2 4\n') == '2\n'
    assert solve('6 5 4 3\n') == '-1\n'
    assert solve('2 2 1 1\n') == '0\n'
    assert solve('10 4 6 10\n') == '-1\n'
    assert solve('3 1 1 1\n') == '-1\n'
    assert solve('2 1 1 1\n') == '1\n'
    assert solve('1000000 51923215 2302 10000\n') == '199\n'
    assert solve('10 11 3 2\n') == '-1\n'
    assert solve('20 50 10 25\n') == '11\n'
    assert solve('10 10 5 20\n') == '20\n'
    assert solve('15 65 5 50\n') == '12\n'
    assert solve('10 19 1 5\n') == '3\n'
    assert solve('10 19 9 5\n') == '3\n'
    assert solve('23 46 12 2\n') == '0\n'
    assert solve('23 46 12 3\n') == '1\n'
    assert solve('20 20 19 1\n') == '0\n'
    assert solve('20 23 17 2\n') == '1\n'
    assert solve('20 18 9 2\n') == '-1\n'
    assert solve('100 70 50 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
