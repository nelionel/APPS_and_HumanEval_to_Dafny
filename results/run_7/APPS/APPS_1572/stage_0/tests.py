import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n1 2 3 5 8 13 21 34 55 89\n') == '10\n'
    assert solve('5\n1 1 1 1 1\n') == '2\n'
    assert solve('1\n1000\n') == '1\n'
    assert solve('51\n1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '50\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('2\n0 0\n') == '2\n'
    assert solve('3\n0 0 0\n') == '3\n'
    assert solve('4\n0 0 0 0\n') == '4\n'
    assert solve('5\n0 0 0 0 0\n') == '5\n'
    assert solve('6\n10 20 30 10 40 50\n') == '4\n'
    assert solve('5\n8 9 17 26 43\n') == '5\n'
    assert solve('12\n1 2 3 5 8 13 0 1 1 2 3 5\n') == '6\n'
    assert solve('13\n1 2 3 5 8 13 7 0 1 1 2 3 5\n') == '6\n'
    assert solve('2\n1 3\n') == '2\n'
    assert solve('2\n7 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
