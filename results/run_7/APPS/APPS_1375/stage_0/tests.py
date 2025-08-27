import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 0 3\n') == '2\n'
    assert solve('4\n0 1 -1 0\n') == '1\n'
    assert solve('2\n4 1\n') == '0\n'
    assert solve('9\n0 0 0 0 0 0 0 0 0\n') == '28\n'
    assert solve('10\n2 5 -2 2 -3 -2 3 5 -5 -2\n') == '0\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('100\n1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1\n') == '2030\n'
    assert solve('6\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '1\n'
    assert solve('10\n1 0 0 0 1 1 1 0 1 1\n') == '2\n'
    assert solve('10\n-2 2 -2 0 -2 -1 1 -1 2 0\n') == '0\n'
    assert solve('4\n0 2 -1 2\n') == '0\n'
    assert solve('5\n3 3 -3 3 3\n') == '3\n'
    assert solve('5\n1 1 1 1 1\n') == '0\n'
    assert solve('8\n-1 -1 -1 -1 -1 -1 -1 -1\n') == '0\n'
    assert solve('2\n0 0\n') == '0\n'
    assert solve('4\n1 -1 0 0\n') == '1\n'
    assert solve('3\n6 -3 6\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
