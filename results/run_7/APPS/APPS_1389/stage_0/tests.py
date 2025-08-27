import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 8\nBBBBBBBB\nBBBBBBBB\nBBBBBBBB\nWWWWWWWW\nWWWWWWWW\nWWWWWWWW\n') == '2\n'
    assert solve('3 3\nWBW\nBWW\nWWW\n') == '4\n'
    assert solve('3 6\nWWBBWW\nWWBBWW\nWWBBWW\n') == '3\n'
    assert solve('4 4\nBBBB\nBBBB\nBBBB\nBBBW\n') == '4\n'
    assert solve('10 9\nBWWWBWWBB\nBBWWBWBBW\nBBWBWBWBB\nBWBWBBBBB\nBBWBWBWBW\nBWWBWWBBW\nWBWWWBWWW\nWBBWBWBWW\nBBWWBWWBB\nBBWWBWWBW\n') == '61\n'
    assert solve('4 1\nW\nW\nB\nB\n') == '2\n'
    assert solve('2 10\nBBWBWWBWBB\nBBBBBBBBBW\n') == '10\n'
    assert solve('100 1\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\n') == '2\n'
    assert solve('1 100\nWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB\n') == '2\n'
    assert solve('4 5\nBWWBB\nBWBBW\nWBWWW\nWBWWB\n') == '13\n'
    assert solve('2 9\nWBBBWBBBW\nBWWBBBBBB\n') == '9\n'
    assert solve('6 6\nBBWWWB\nWBBBWB\nBBBBBW\nWWWWWW\nBBBBBW\nBWWBBB\n') == '16\n'
    assert solve('1 1\nW\n') == '1\n'
    assert solve('1 1\nB\n') == '1\n'
    assert solve('1 8\nWWBWWWWW\n') == '3\n'
    assert solve('2 8\nBBBBBBBB\nBBBBBBBB\n') == '1\n'
    assert solve('1 52\nBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB\n') == '1\n'
    assert solve('11 8\nWWWWWWWW\nWWWWWWWW\nWWWWWWWW\nWWWWWWWW\nWWWWWWWW\nWWWBWWWW\nWWWWWWWW\nWBWWWWWW\nWWWWWWWW\nWWWWWWWW\nWWWWWWWW\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
