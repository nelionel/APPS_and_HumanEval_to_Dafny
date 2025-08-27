import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n0 1 1 0 0 1\n') == '3\n'
    assert solve('5 3\n1 0 0 0 1\n') == '2\n'
    assert solve('5 10\n0 0 0 0 0\n') == '-1\n'
    assert solve('10 3\n0 0 1 1 0 1 0 0 0 1\n') == '3\n'
    assert solve('3 6\n1 1 1\n') == '1\n'
    assert solve('4 3\n1 1 1 1\n') == '1\n'
    assert solve('2 888\n1 0\n') == '1\n'
    assert solve('6 1\n1 1 0 0 1 1\n') == '-1\n'
    assert solve('1 81\n0\n') == '-1\n'
    assert solve('3 1\n1 0 1\n') == '-1\n'
    assert solve('69 2\n0 0 0 0 0 0 1 0 1 1 0 1 1 1 0 0 0 0 0 0 0 1 1 1 1 1 0 1 1 1 0 1 1 1 0 1 0 1 1 1 0 0 0 0 0 0 0 1 1 0 0 0 1 1 1 0 1 0 0 1 0 0 0 1 0 0 0 1 0\n') == '-1\n'
    assert solve('25 12\n0 1 1 0 1 0 1 0 1 0 0 1 1 0 1 0 1 1 1 1 0 0 1 0 0\n') == '2\n'
    assert solve('1 769\n0\n') == '-1\n'
    assert solve('1 79\n0\n') == '-1\n'
    assert solve('1 502\n1\n') == '1\n'
    assert solve('7 3\n1 1 1 1 1 0 0\n') == '2\n'
    assert solve('6 4\n1 0 1 0 0 0\n') == '1\n'
    assert solve('19 8\n0 1 0 0 1 1 0 1 0 0 1 0 0 0 0 0 0 0 0\n') == '-1\n'
    assert solve('16 4\n0 0 0 1 1 0 1 0 0 0 0 0 0 1 0 0\n') == '3\n'
    assert solve('2 1\n1 0\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
