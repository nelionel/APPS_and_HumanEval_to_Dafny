import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == '1 0 \n0 0 \n'
    assert solve('3 2\n') == '1 0 0 \n0 1 0 \n0 0 0 \n'
    assert solve('2 5\n') == '-1\n'
    assert solve('1 0\n') == '0 \n'
    assert solve('1 1\n') == '1 \n'
    assert solve('20 401\n') == '-1\n'
    assert solve('100 10001\n') == '-1\n'
    assert solve('2 3\n') == '1 1 \n1 0 \n'
    assert solve('4 5\n') == '1 1 1 0 \n1 0 0 0 \n1 0 0 0 \n0 0 0 0 \n'
    assert solve('5 6\n') == '1 1 1 0 0 \n1 1 0 0 0 \n1 0 0 0 0 \n0 0 0 0 0 \n0 0 0 0 0 \n'
    assert solve('5 24\n') == '1 1 1 1 1 \n1 1 1 1 1 \n1 1 1 1 1 \n1 1 1 1 1 \n1 1 1 1 0 \n'
    assert solve('2 0\n') == '0 0 \n0 0 \n'
    assert solve('3 5\n') == '1 1 1 \n1 0 0 \n1 0 0 \n'
    assert solve('3 3\n') == '1 1 0 \n1 0 0 \n0 0 0 \n'
    assert solve('5 10\n') == '1 1 1 1 1 \n1 1 0 0 0 \n1 0 0 0 0 \n1 0 0 0 0 \n1 0 0 0 0 \n'
    assert solve('3 4\n') == '1 1 0 \n1 1 0 \n0 0 0 \n'
    assert solve('4 3\n') == '1 1 0 0 \n1 0 0 0 \n0 0 0 0 \n0 0 0 0 \n'
    assert solve('1 1000000\n') == '-1\n'
    assert solve('3 6\n') == '1 1 1 \n1 1 0 \n1 0 0 \n'
    assert solve('1 2\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
