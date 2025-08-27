import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n2 1 -3\n') == '3\n'
    assert solve('2 4\n-1 1\n') == '4\n'
    assert solve('4 10\n2 4 1 2\n') == '2\n'
    assert solve('2 10\n-1 2\n') == '9\n'
    assert solve('3 4\n-3 -4 4\n') == '0\n'
    assert solve('10 1\n-1 -1 3 -4 2 3 0 -3 3 2\n') == '0\n'
    assert solve('5 21\n-3 2 -4 -1 -5\n') == '11\n'
    assert solve('5 9\n-2 -1 2 -1 -2\n') == '6\n'
    assert solve('8 7\n-5 0 -3 1 -1 5 0 -6\n') == '0\n'
    assert solve('3 4\n-2 -1 0\n') == '2\n'
    assert solve('1 1000000000\n0\n') == '1000000001\n'
    assert solve('2 1000000000\n-1000000 -1000000\n') == '998000001\n'
    assert solve('2 1000000000\n1000000 -1000000\n') == '999000001\n'
    assert solve('2 1000000000\n-1000000 1000000\n') == '999000001\n'
    assert solve('2 1000000000\n1000000 1000000\n') == '998000001\n'
    assert solve('102 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '0\n'
    assert solve('1 1234564\n1\n') == '1234564\n'
    assert solve('3 4\n1 2 3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
