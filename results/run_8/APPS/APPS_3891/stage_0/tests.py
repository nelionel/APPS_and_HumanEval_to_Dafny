import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 6\nWWBBBW\nWWBBBW\nWWBBBW\nWWWWWW\nWWWWWW\n') == '2 4\n'
    assert solve('3 3\nWWW\nBWW\nWWW\n') == '2 1\n'
    assert solve('5 5\nWWWWW\nWBBBW\nWBBBW\nWBBBW\nWWWWW\n') == '3 3\n'
    assert solve('3 3\nBBB\nBBB\nBBB\n') == '2 2\n'
    assert solve('3 3\nWBW\nWWW\nWWW\n') == '1 2\n'
    assert solve('3 3\nWWB\nWWW\nWWW\n') == '1 3\n'
    assert solve('3 3\nWWW\nWBW\nWWW\n') == '2 2\n'
    assert solve('3 3\nWWW\nWWB\nWWW\n') == '2 3\n'
    assert solve('3 3\nWWW\nWWW\nBWW\n') == '3 1\n'
    assert solve('3 3\nWWW\nWWW\nWBW\n') == '3 2\n'
    assert solve('3 3\nWWW\nWWW\nWWB\n') == '3 3\n'
    assert solve('1 89\nWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW\n') == '1 45\n'
    assert solve('96 1\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nW\nB\nW\nW\nW\nW\nW\nW\nW\n') == '89 1\n'
    assert solve('1 1\nB\n') == '1 1\n'
    assert solve('3 3\nBWW\nWWW\nWWW\n') == '1 1\n'
    assert solve('2 3\nWWB\nWWW\n') == '1 3\n'
    assert solve('3 5\nWWWWW\nWWWWW\nWWWWB\n') == '3 5\n'
    assert solve('1 1\nB\n') == '1 1\n'
    assert solve('1 5\nWWWWB\n') == '1 5\n'
    assert solve('3 3\nWWW\nWBW\nWWW\n') == '2 2\n'
    print('OK')

if __name__ == '__main__':
    main()
