import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 -1\n') == '3\n'
    assert solve('5\n28 35 7 14 21\n') == '4\n'
    assert solve('11\n-9 -1 -10 9 7 -4 0 -8 -3 3 5\n') == '5\n'
    assert solve('10\n-4 -8 -8 8 -9 0 -7 9 1 0\n') == '4\n'
    assert solve('2\n2 2\n') == '2\n'
    assert solve('4\n1 -1 0 -2\n') == '4\n'
    assert solve('2\n1000000000 1000000000\n') == '2\n'
    assert solve('3\n1 1 2\n') == '3\n'
    assert solve('5\n0 0 0 0 0\n') == '5\n'
    assert solve('6\n1 -1 0 -1 -1 -2\n') == '6\n'
    assert solve('5\n-7 0 -7 -7 -14\n') == '5\n'
    assert solve('3\n0 -44 -49\n') == '2\n'
    assert solve('5\n-1 1 0 0 0\n') == '3\n'
    assert solve('2\n0 0\n') == '2\n'
    assert solve('3\n0 0 0\n') == '3\n'
    assert solve('4\n0 0 0 0\n') == '4\n'
    assert solve('5\n0 0 0 0 0\n') == '5\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
