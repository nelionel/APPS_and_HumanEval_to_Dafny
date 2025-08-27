import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nBBW\n') == '1\n2 '
    assert solve('5\nBWBWB\n') == '3\n1 1 1 '
    assert solve('4\nWWWW\n') == '0\n'
    assert solve('4\nBBBB\n') == '1\n4 '
    assert solve('13\nWBBBBWWBWBBBW\n') == '3\n4 1 3 '
    assert solve('1\nB\n') == '1\n1 '
    assert solve('2\nBB\n') == '1\n2 '
    assert solve('100\nWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWB\n') == '50\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 '
    assert solve('1\nW\n') == '0\n'
    assert solve('2\nWW\n') == '0\n'
    assert solve('2\nWB\n') == '1\n1 '
    assert solve('2\nBW\n') == '1\n1 '
    assert solve('3\nBBB\n') == '1\n3 '
    assert solve('3\nBWB\n') == '2\n1 1 '
    assert solve('3\nWBB\n') == '1\n2 '
    assert solve('3\nWWB\n') == '1\n1 '
    assert solve('3\nWBW\n') == '1\n1 '
    assert solve('3\nBWW\n') == '1\n1 '
    assert solve('3\nWWW\n') == '0\n'
    assert solve('100\nBBBWWWWWWBBWWBBWWWBBWBBBBBBBBBBBWBBBWBBWWWBBWWBBBWBWWBBBWWBBBWBBBBBWWWBWWBBWWWWWWBWBBWWBWWWBWBWWWWWB\n') == '21\n3 2 2 2 11 3 2 2 3 1 3 3 5 1 2 1 2 1 1 1 1 '
    print('OK')

if __name__ == '__main__':
    main()
