import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0\n1\n1\n') == '0.666667\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n0\n1\n') == '0.5\n'
    assert solve('9\n0\n0\n0\n0\n0\n0\n0\n0\n1\n') == '0.111111\n'
    assert solve('5\n1\n1\n1\n0\n1\n') == '1\n'
    assert solve('9\n1\n0\n0\n1\n0\n1\n1\n1\n1\n') == '1\n'
    assert solve('9\n1\n1\n1\n0\n0\n1\n1\n1\n0\n') == '1\n'
    assert solve('9\n1\n0\n0\n0\n0\n1\n1\n1\n1\n') == '1\n'
    assert solve('6\n0\n0\n1\n1\n1\n0\n') == '0.6\n'
    assert solve('6\n0\n1\n1\n0\n1\n0\n') == '0.666667\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('7\n1\n0\n1\n0\n0\n0\n0\n') == '1\n'
    assert solve('8\n1\n1\n0\n1\n1\n0\n0\n1\n') == '1\n'
    assert solve('5\n0\n1\n1\n0\n1\n') == '0.666667\n'
    assert solve('5\n0\n0\n0\n1\n0\n') == '0.25\n'
    assert solve('9\n0\n1\n0\n1\n0\n1\n0\n0\n0\n') == '0.5\n'
    assert solve('9\n0\n0\n1\n0\n0\n0\n0\n0\n1\n') == '0.333333\n'
    assert solve('2\n0\n1\n') == '0.5\n'
    assert solve('6\n1\n1\n1\n0\n1\n0\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
