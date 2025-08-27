import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 1 0\n') == '3\n1 2\n2 3\n2 4\n'
    assert solve('6\n2 0 1 3 2 0\n') == '5\n1 4\n1 5\n4 3\n4 2\n4 6\n'
    assert solve('3\n0 2 2\n') == '-1\n'
    assert solve('2\n0 0\n') == '-1\n'
    assert solve('2\n1 0\n') == '1\n1 2\n'
    assert solve('2\n0 1\n') == '-1\n'
    assert solve('2\n1 1\n') == '1\n1 2\n'
    assert solve('3\n1 1 0\n') == '2\n1 2\n2 3\n'
    assert solve('3\n0 1 1\n') == '-1\n'
    assert solve('3\n1 0 0\n') == '-1\n'
    assert solve('3\n2 0 0\n') == '2\n1 2\n1 3\n'
    assert solve('3\n1 0 1\n') == '2\n1 3\n3 2\n'
    assert solve('3\n1 1 1\n') == '2\n1 2\n2 3\n'
    assert solve('40\n3 3 2 1 0 0 0 4 5 4 0 0 0 1 0 0 0 0 0 0 0 0 0 1 0 0 0 2 3 2 0 1 0 0 2 0 3 0 1 0\n') == '-1\n'
    assert solve('4\n2 0 0 0\n') == '-1\n'
    assert solve('4\n2 0 0 1\n') == '3\n1 4\n1 2\n4 3\n'
    assert solve('4\n2 0 1 0\n') == '3\n1 3\n1 2\n3 4\n'
    assert solve('4\n2 1 0 0\n') == '3\n1 2\n1 3\n2 4\n'
    assert solve('100\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '-1\n'
    assert solve('100\n98 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
