import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\nWWBW\nBWWW\nWWWB\n') == 'NO\n'
    assert solve('3 1\nB\nB\nW\n') == 'YES\n'
    assert solve('1 1\nB\n') == 'YES\n'
    assert solve('1 2\nBB\n') == 'YES\n'
    assert solve('2 1\nB\nB\n') == 'YES\n'
    assert solve('1 2\nBW\n') == 'YES\n'
    assert solve('2 1\nW\nB\n') == 'YES\n'
    assert solve('5 5\nWBBBW\nWBBBW\nWBBWW\nWBBBW\nWWWWW\n') == 'NO\n'
    assert solve('5 5\nWBBWW\nBBBWW\nBBBWW\nBBBWW\nBBBBB\n') == 'YES\n'
    assert solve('5 5\nWWWBB\nBBBBB\nWWWBB\nWWWBB\nWWWBW\n') == 'YES\n'
    assert solve('5 5\nWBBBW\nWBBWW\nWBBWW\nBBBWW\nBBWWW\n') == 'NO\n'
    assert solve('5 5\nWBBBB\nWBBBB\nWBBBB\nBBBBB\nBBBBB\n') == 'YES\n'
    assert solve('5 5\nWWWWB\nWBBBB\nBBBBB\nBBBBB\nWBBBB\n') == 'YES\n'
    assert solve('5 5\nWWBWW\nWWBWW\nWWBBB\nBBBBB\nWWWWW\n') == 'YES\n'
    assert solve('50 1\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nB\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\n') == 'YES\n'
    assert solve('1 50\nWWWWWWWWWWWWWWWWWWWWWBBBBBBBBBBBBBBBBBBBBBBBWWWWWW\n') == 'YES\n'
    assert solve('50 2\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWW\nWB\nWB\nWB\nWB\nWB\nWB\nWB\nWB\nWB\nWB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBB\nBW\nBW\nBW\nBW\nBW\nBW\nBW\nWW\nWW\nWW\n') == 'NO\n'
    assert solve('5 5\nWWWWW\nWWWWW\nWWWWW\nWWWWW\nWWBWW\n') == 'YES\n'
    assert solve('5 5\nWWWWW\nWWWWW\nWWWWW\nWBBBB\nWWWWW\n') == 'YES\n'
    assert solve('5 5\nWWWWW\nWWWBW\nWWWBW\nWWWBB\nWWWWW\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
