import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 1\nBWBBWW\n') == 'WBBBWW\n'
    assert solve('7 3\nWBWBWBW\n') == 'WWWWWWW\n'
    assert solve('6 4\nBWBWBW\n') == 'BWBWBW\n'
    assert solve('4 5\nBWBB\n') == 'BBBB\n'
    assert solve('16 7\nWBBWBWWBBWBWWBWW\n') == 'WBBBWWWBBBWWWWWW\n'
    assert solve('16 19\nBWWWBBBWWBWBBBWB\n') == 'BWWWBBBWWWBBBBBB\n'
    assert solve('10 1000000000\nBBWWBBWWBB\n') == 'BBWWBBWWBB\n'
    assert solve('12 1000000000\nBBWWBBWWBBWW\n') == 'BBWWBBWWBBWW\n'
    assert solve('3 1000000000\nWWB\n') == 'WWW\n'
    assert solve('3 1\nBWB\n') == 'BBB\n'
    assert solve('16 1000000000\nBWBWBWBWBWBWBWBW\n') == 'BWBWBWBWBWBWBWBW\n'
    assert solve('3 2\nBWB\n') == 'BBB\n'
    assert solve('3 3\nWBW\n') == 'WWW\n'
    assert solve('3 3\nWWW\n') == 'WWW\n'
    assert solve('3 1\nWWB\n') == 'WWW\n'
    assert solve('3 1\nBWW\n') == 'WWW\n'
    assert solve('3 1\nBBW\n') == 'BBB\n'
    assert solve('3 1\nWBW\n') == 'WWW\n'
    assert solve('16 20\nBWBWWBBBWWWWWBWB\n') == 'BBWWWBBBWWWWWWBB\n'
    assert solve('16 11\nBWWBBWBBWBWWWWWB\n') == 'BWWBBBBBBWWWWWWB\n'
    print('OK')

if __name__ == '__main__':
    main()
