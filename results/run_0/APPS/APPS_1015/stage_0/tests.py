import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 0 0 0 1\n') == '0 2 3 3 3 3 3 3 3 3 3 \n'
    assert solve('12\n0 0 0 0 1 1 1 1 0 1 1 0\n') == '9 12 13 14 14 14 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 15 \n'
    assert solve('2\n0 1\n') == '0 0 \n'
    assert solve('1\n0\n') == '0 \n'
    assert solve('1\n1\n') == '0 \n'
    assert solve('2\n1 0\n') == '0 0 \n'
    assert solve('2\n0 0\n') == '0 0 \n'
    assert solve('2\n1 1\n') == '0 0 \n'
    assert solve('3\n0 0 0\n') == '0 0 0 0 \n'
    assert solve('3\n0 0 1\n') == '0 1 1 1 \n'
    assert solve('3\n0 1 0\n') == '1 1 1 1 \n'
    assert solve('3\n0 1 1\n') == '0 0 0 0 \n'
    assert solve('3\n1 0 0\n') == '0 1 1 1 \n'
    assert solve('3\n1 0 1\n') == '0 0 0 0 \n'
    assert solve('3\n1 1 0\n') == '0 0 0 0 \n'
    assert solve('3\n1 1 1\n') == '0 0 0 0 \n'
    assert solve('10\n0 0 0 0 1 0 0 1 0 0\n') == '20 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 21 \n'
    assert solve('10\n0 1 1 0 0 1 1 1 0 0\n') == '8 9 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 10 \n'
    assert solve('10\n0 1 0 1 1 0 0 1 0 0\n') == '13 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 14 \n'
    assert solve('10\n0 1 1 1 1 0 1 1 0 0\n') == '5 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 \n'
    print('OK')

if __name__ == '__main__':
    main()
