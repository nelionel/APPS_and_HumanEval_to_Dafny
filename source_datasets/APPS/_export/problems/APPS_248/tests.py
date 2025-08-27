import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 2 1\n') == '6\n'
    assert solve('1 1 1 2\n') == '31\n'
    assert solve('2 12 3 1\n') == '0\n'
    assert solve('4 6 2 1\n') == '3\n'
    assert solve('4 6 2 2\n') == '122\n'
    assert solve('6 4 2 2\n') == '435\n'
    assert solve('10 1 3 3\n') == '112812\n'
    assert solve('5 3 1 1\n') == '8\n'
    assert solve('50 22 5 5\n') == '876439301\n'
    assert solve('6 20 1 1\n') == '0\n'
    assert solve('42 42 2 3\n') == '6937\n'
    assert solve('42 42 3 2\n') == '1085\n'
    assert solve('45 54 4 5\n') == '433203628\n'
    assert solve('6 5 4 3\n') == '282051\n'
    assert solve('42 42 42 42\n') == '284470145\n'
    assert solve('1 100 42 42\n') == '58785421\n'
    assert solve('1 100 1000 100\n') == '542673827\n'
    assert solve('1 1 1000 100\n') == '922257788\n'
    assert solve('100 100 1000 100\n') == '922257788\n'
    assert solve('1 8 1 4\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
