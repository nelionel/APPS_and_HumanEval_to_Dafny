import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n0 0 1\n1 1 0\n1 1 0\n0 0 1\n') == '2\n'
    assert solve('3 3\n0 0 0\n0 0 0\n0 0 0\n') == '3\n'
    assert solve('8 1\n0\n1\n1\n0\n0\n1\n1\n0\n') == '2\n'
    assert solve('10 4\n0 0 1 0\n0 0 1 0\n1 1 0 1\n0 0 1 1\n1 0 1 0\n1 0 1 0\n0 0 1 1\n1 1 0 1\n0 0 1 0\n0 0 1 0\n') == '5\n'
    assert solve('10 3\n0 0 0\n1 1 1\n1 1 0\n0 0 0\n0 1 1\n0 1 1\n0 0 0\n1 1 0\n1 1 1\n0 0 0\n') == '5\n'
    assert solve('8 4\n1 0 0 0\n1 1 0 0\n1 0 0 1\n1 1 1 1\n0 0 1 1\n0 1 0 1\n0 1 1 1\n1 0 0 0\n') == '8\n'
    assert solve('2 9\n1 0 0 1 1 1 0 1 0\n1 0 0 1 0 0 0 1 1\n') == '2\n'
    assert solve('10 3\n0 1 0\n1 1 1\n1 0 1\n0 0 1\n1 0 1\n1 0 0\n1 1 0\n1 1 1\n1 0 1\n0 0 1\n') == '10\n'
    assert solve('8 4\n1 1 0 1\n0 0 0 0\n0 0 0 0\n1 1 0 1\n1 1 0 1\n0 0 0 0\n0 0 0 0\n1 1 0 1\n') == '2\n'
    assert solve('8 7\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n1 1 0 0 1 1 0\n') == '1\n'
    assert solve('6 5\n0 0 1 0 1\n1 0 0 1 0\n1 1 1 0 0\n1 0 1 1 0\n0 0 0 0 0\n1 0 1 0 0\n') == '6\n'
    assert solve('1 69\n0 0 1 1 1 1 0 0 1 1 1 0 0 0 1 1 1 1 1 1 1 0 0 1 0 0 1 1 1 0 0 1 1 0 1 1 1 1 0 0 0 0 0 0 1 1 1 0 1 1 0 1 0 0 1 0 0 0 1 1 1 1 1 1 1 1 0 1 0\n') == '1\n'
    assert solve('8 20\n0 0 1 1 1 1 0 0 0 0 1 1 1 1 0 0 0 1 1 0\n1 0 1 0 1 0 0 0 0 1 0 1 0 1 1 0 1 1 1 1\n1 0 1 0 1 0 0 0 0 1 0 1 0 1 1 0 1 1 1 1\n0 0 1 1 1 1 0 0 0 0 1 1 1 1 0 0 0 1 1 0\n0 0 1 1 1 1 0 0 0 0 1 1 1 1 0 0 0 1 1 0\n1 0 1 0 1 0 0 0 0 1 0 1 0 1 1 0 1 1 1 1\n1 0 1 0 1 0 0 0 0 1 0 1 0 1 1 0 1 1 1 1\n0 0 1 1 1 1 0 0 0 0 1 1 1 1 0 0 0 1 1 0\n') == '2\n'
    assert solve('1 1\n0\n') == '1\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('2 2\n1 0\n0 1\n') == '2\n'
    assert solve('2 2\n0 1\n0 1\n') == '1\n'
    assert solve('1 2\n0 1\n') == '1\n'
    assert solve('1 100\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '1\n'
    assert solve('1 100\n1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
