import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 0 5 0\n') == '0\n'
    assert solve('11\n5 5 5 5 5 5 5 5 0 5 5\n') == '5555555550\n'
    assert solve('7\n5 5 5 5 5 5 5\n') == '-1\n'
    assert solve('1\n5\n') == '-1\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('11\n5 0 5 5 5 0 0 5 5 5 5\n') == '0\n'
    assert solve('23\n5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 0 0 0 0 0\n') == '55555555555555555500000\n'
    assert solve('9\n5 5 5 5 5 5 5 5 5\n') == '-1\n'
    assert solve('24\n5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 0 0 0 0 0\n') == '55555555555555555500000\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('10\n5 5 5 5 5 0 0 5 0 5\n') == '0\n'
    assert solve('3\n5 5 0\n') == '0\n'
    assert solve('5\n5 5 0 5 5\n') == '0\n'
    assert solve('14\n0 5 5 0 0 0 0 0 0 5 5 5 5 5\n') == '0\n'
    assert solve('3\n5 5 5\n') == '-1\n'
    assert solve('3\n0 5 5\n') == '0\n'
    assert solve('13\n0 0 5 0 5 0 5 5 0 0 0 0 0\n') == '0\n'
    assert solve('9\n5 5 0 5 5 5 5 5 5\n') == '0\n'
    assert solve('8\n0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('101\n5 0 0 0 0 0 0 0 5 0 0 0 0 5 0 0 5 0 0 0 0 0 5 0 0 0 0 0 0 0 0 5 0 0 5 0 0 0 0 0 0 0 5 0 0 5 0 0 0 5 0 0 0 0 0 0 0 0 0 0 0 0 0 0 5 0 0 0 0 0 0 0 0 0 0 5 0 0 0 0 5 0 0 0 0 0 0 0 0 0 5 0 0 5 0 0 0 0 5 0 0\n') == '5555555550000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
