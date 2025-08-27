import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n8 6 4 2 1 4 7 10 2\n') == '3\n'
    assert solve('9\n-1 6 -1 2 -1 4 7 -1 2\n') == '3\n'
    assert solve('5\n-1 -1 -1 -1 -1\n') == '1\n'
    assert solve('7\n-1 -1 4 5 1 2 3\n') == '2\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('1\n65\n') == '1\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('1\n-1\n') == '1\n'
    assert solve('2\n1000000000 1000000000\n') == '1\n'
    assert solve('2\n1000000000 -1\n') == '1\n'
    assert solve('2\n-1 1000000000\n') == '1\n'
    assert solve('2\n-1 -1\n') == '1\n'
    assert solve('3\n999999999 1000000000 -1\n') == '1\n'
    assert solve('3\n999999999 -1 1000000000\n') == '2\n'
    assert solve('3\n1000000000 999999999 1000000000\n') == '2\n'
    assert solve('3\n-1 1000000000 999999999\n') == '1\n'
    assert solve('3\n-1 1000000000 -1\n') == '1\n'
    assert solve('3\n-1 1 2\n') == '2\n'
    assert solve('3\n-1 1 1000000000\n') == '2\n'
    assert solve('5\n-1 1 7 -1 5\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
