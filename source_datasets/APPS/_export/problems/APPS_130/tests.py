import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\nWWWW\nWWWB\nWWWB\nWWBB\nWWWW\n') == '5\n'
    assert solve('1 2\nBB\n') == '-1\n'
    assert solve('3 3\nWWW\nWWW\nWWW\n') == '1\n'
    assert solve('100 1\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nB\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nB\n') == '-1\n'
    assert solve('1 1\nW\n') == '1\n'
    assert solve('2 4\nWWWW\nWBWW\n') == '0\n'
    assert solve('4 5\nWWWWW\nBBWWW\nBBWWW\nWWWWW\n') == '0\n'
    assert solve('5 4\nWWWW\nWWWW\nWWWB\nWWWW\nWWWW\n') == '0\n'
    assert solve('10 5\nWWWWB\nWWWWW\nWWWBB\nWWBWW\nWWWWW\nWWWWW\nWWWWW\nWWWWW\nWWWWW\nWWWWW\n') == '12\n'
    assert solve('5 10\nWWWWWWWWWW\nWWWWBWBBWW\nWWWWWWWWWW\nWWWWBWWWWW\nWWWWWWBWWW\n') == '11\n'
    assert solve('20 10\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWBBWBWWWW\nWWBWWBWWWW\nWWWWBWWWWW\nWWWWBWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\nWWWWWWWWWW\n') == '9\n'
    assert solve('10 20\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWWW\nWWWWWWWWWWWWWWWWWWBW\nWWWWWWWWWWWWWWWWWBWW\nWWWWWWWWWWWWWWWWWWWW\n') == '2\n'
    assert solve('1 1\nW\n') == '1\n'
    assert solve('1 1\nB\n') == '0\n'
    assert solve('2 2\nWW\nWW\n') == '1\n'
    assert solve('2 2\nWW\nWB\n') == '0\n'
    assert solve('2 2\nWW\nBW\n') == '0\n'
    assert solve('2 2\nWW\nBB\n') == '2\n'
    assert solve('2 2\nWB\nWW\n') == '0\n'
    assert solve('2 2\nWB\nWB\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
