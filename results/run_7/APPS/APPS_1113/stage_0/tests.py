import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1 2 1\n') == '-1'
    assert solve('3\n1 0 1\n') == '1'
    assert solve('4\n0 1 2 239\n') == '4'
    assert solve('1\n0\n') == '-1'
    assert solve('1\n1\n') == '1'
    assert solve('1\n1000000000\n') == '1'
    assert solve('2\n0 0\n') == '-1'
    assert solve('2\n0 1\n') == '-1'
    assert solve('2\n0 1000000000\n') == '2'
    assert solve('2\n0 2\n') == '2'
    assert solve('2\n1 1\n') == '1'
    assert solve('2\n1 2\n') == '1'
    assert solve('2\n0 2\n') == '2'
    assert solve('2\n1 1\n') == '1'
    assert solve('5\n0 0 0 0 0\n') == '-1'
    assert solve('3\n0 0 2\n') == '3'
    assert solve('2\n0 0\n') == '-1'
    assert solve('3\n0 1 1000000000\n') == '3'
    assert solve('5\n0 0 2 3 4\n') == '3'
    assert solve('4\n0 0 2 1\n') == '3'
    print('OK')

if __name__ == '__main__':
    main()
