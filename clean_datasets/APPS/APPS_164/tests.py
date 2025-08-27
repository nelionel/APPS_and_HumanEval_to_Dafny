import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 10 13 10 3 1\n') == '4.3750000000\n'
    assert solve('1 4 6 2 2 1\n') == '-1\n'
    assert solve('3 10 15 17 9 2\n') == '11.3333333333\n'
    assert solve('4 9 30 3 3 1\n') == '-1\n'
    assert solve('4 9 13 2 3 1\n') == '-1\n'
    assert solve('4 9 13 1 1 1\n') == '-1\n'
    assert solve('1 9 10 6 6 3\n') == '4.5000000000\n'
    assert solve('4 9 24 10 3 1\n') == '4.7368421053\n'
    assert solve('4 9 20 10 3 1\n') == '4.6666666667\n'
    assert solve('1 8 10 8 3 3\n') == '3.4285714286\n'
    assert solve('2 9 10 4 6 3\n') == '2.6666666667\n'
    assert solve('2 9 10 6 3 3\n') == '-1\n'
    assert solve('1 9 10 7 3 3\n') == '3.0000000000\n'
    assert solve('1 9 10 9 5 3\n') == '5.4000000000\n'
    assert solve('2 9 10 6 5 3\n') == '3.0000000000\n'
    assert solve('1 9 10 5 5 3\n') == '3.0000000000\n'
    assert solve('2 9 10 9 3 3\n') == '3.0000000000\n'
    assert solve('1 9 10 9 5 3\n') == '5.4000000000\n'
    assert solve('1 8 10 3 3 3\n') == '-1\n'
    assert solve('1 9 10 5 5 3\n') == '3.0000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
