import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 0 0 1 1\nSESNW\n') == '4\n'
    assert solve('10 5 3 3 6\nNENSWESNEE\n') == '-1\n'
    assert solve('19 -172106364 -468680119 -172106365 -468680119\nSSEEESSSESESWSEESSS\n') == '13\n'
    assert solve('39 -1000000000 -1000000000 -999999997 -1000000000\nENEENWSWSSWESNSSEESNSESWSWNSWESNENWNWEE\n') == '4\n'
    assert solve('41 -264908123 -86993764 -264908123 -86993723\nNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN\n') == '41\n'
    assert solve('34 -1000000000 -1000000000 -999999983 -1000000000\nEEEEESSEWNSSSESWEWSWESEWSEESNEWEEE\n') == '-1\n'
    assert solve('1 0 0 0 -1\nS\n') == '1\n'
    assert solve('1 5 5 5 6\nE\n') == '-1\n'
    assert solve('15 1 1 1 2\nNNNNNNNNNNNNNNN\n') == '1\n'
    assert solve('11 1 1 1 2\nNNNNNNNNNNN\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
