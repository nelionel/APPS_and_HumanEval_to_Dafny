import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\nBWWW\nWBBW\nWBBW\nWWWB\n') == '4\n'
    assert solve('3 1\nBWB\nWWB\nBWB\n') == '2\n'
    assert solve('5 3\nBWBBB\nBWBBB\nBBBBB\nBBBBB\nWBBBW\n') == '2\n'
    assert solve('2 2\nBW\nWB\n') == '4\n'
    assert solve('2 1\nWW\nWW\n') == '4\n'
    assert solve('1 1\nB\n') == '2\n'
    assert solve('1 1\nW\n') == '2\n'
    assert solve('2 1\nBB\nWW\n') == '2\n'
    assert solve('2 1\nBB\nBB\n') == '0\n'
    assert solve('4 2\nWBBB\nBBWB\nWBWW\nWWBW\n') == '2\n'
    assert solve('6 3\nBWWBBW\nWWWBBB\nWBWWBB\nWWBWBW\nWWWWWW\nBBWWBB\n') == '3\n'
    assert solve('7 3\nWWWWWWW\nBWWWWWB\nWWWWBWW\nWBBBWWB\nBBWWBBB\nWBBWWWW\nBWBBBWB\n') == '3\n'
    assert solve('7 3\nBWBBWBW\nWWWBBWW\nWBBBBBW\nBWBWBBB\nWWBWWBB\nBWBWBBW\nBBWWWBB\n') == '2\n'
    assert solve('7 3\nWWWWBWB\nBWWWBBW\nWBWBBWB\nWWBWWBW\nBBWBBBB\nWWBBWBW\nWBBBBWW\n') == '1\n'
    assert solve('9 4\nBWBBWWWWW\nWWBWBWWWW\nWBWBBBBBB\nBWWWBBBWW\nWWBWBWBWW\nWBWWBBWWB\nWWWBWBWBW\nBBWBBBWWW\nWWWWBBWBW\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
