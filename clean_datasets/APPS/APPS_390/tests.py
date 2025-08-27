import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 100 1\n0 1 2 1 2\n') == '101\n'
    assert solve('3 10 12\n1 2 0\n') == '-1\n'
    assert solve('3 12 1\n0 1 0\n') == '0\n'
    assert solve('10 1 9\n1 2 1 0 1 0 1 0 0 1\n') == '-1\n'
    assert solve('7 16 16\n1 1 2 2 0 2 1\n') == '48\n'
    assert solve('13 61 9\n0 0 2 0 1 0 2 1 0 0 2 2 2\n') == '-1\n'
    assert solve('20 53 67\n1 2 1 2 0 0 0 2 2 2 1 0 0 2 0 0 0 1 1 2\n') == '413\n'
    assert solve('1 100 1\n0\n') == '0\n'
    assert solve('1 1 100\n2\n') == '1\n'
    assert solve('1 100 1\n2\n') == '1\n'
    assert solve('2 9 6\n2 2\n') == '12\n'
    assert solve('2 89 7\n0 0\n') == '0\n'
    assert solve('3 79 30\n0 2 2\n') == '109\n'
    assert solve('4 65 44\n1 2 0 1\n') == '65\n'
    assert solve('5 55 62\n0 1 1 0 1\n') == '-1\n'
    assert solve('6 36 80\n0 2 1 0 1 1\n') == '-1\n'
    assert solve('7 14 98\n1 0 1 2 2 0 1\n') == '112\n'
    assert solve('8 4 13\n2 2 1 2 1 2 2 2\n') == '42\n'
    assert solve('9 90 31\n1 0 0 0 0 2 0 0 2\n') == '121\n'
    assert solve('10 99 62\n1 2 1 0 2 0 0 2 2 0\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
