import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4 3\n') == '4\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('2 3 3\n') == '2\n'
    assert solve('0 1 0\n') == '0\n'
    assert solve('0 3 3\n') == '2\n'
    assert solve('4 0 4\n') == '2\n'
    assert solve('1000000000 1000000000 1000000000\n') == '1000000000\n'
    assert solve('100 99 56\n') == '85\n'
    assert solve('1000 1000 1002\n') == '1000\n'
    assert solve('0 1 1000000000\n') == '1\n'
    assert solve('500000000 1000000000 500000000\n') == '666666666\n'
    assert solve('1000000000 2000000000 1000000000\n') == '1333333333\n'
    assert solve('2000000000 2000000000 2000000000\n') == '2000000000\n'
    assert solve('0 0 0\n') == '0\n'
    assert solve('1 2000000000 1000000000\n') == '1000000000\n'
    assert solve('1585222789 1889821127 2000000000\n') == '1825014638\n'
    assert solve('10000 7500 7500\n') == '8333\n'
    assert solve('150000 75000 75000\n') == '100000\n'
    assert solve('999288131 55884921 109298382\n') == '165183303\n'
    assert solve('100500 100500 3\n') == '67001\n'
    print('OK')

if __name__ == '__main__':
    main()
