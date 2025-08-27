import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 2 1\n1 1 1\n1 1 1\n1 1 1\n2 2 2\n2 2 2\n2 2 2\n') == '1 9\n'
    assert solve('8 1 1\n2 2 1\n3 3 1\n3 1 3\n1 1 1\n2 1 1\n1 2 3\n') == '5 2\n'
    assert solve('5 1 1\n1 2 2\n2 2 2\n2 2 2\n1 2 2\n2 2 2\n2 2 2\n') == '0 0\n'
    assert solve('1 1 1\n3 3 1\n1 1 1\n3 2 2\n2 2 2\n1 3 1\n3 3 2\n') == '0 0\n'
    assert solve('1 3 1\n1 3 3\n2 3 2\n2 1 3\n1 3 2\n3 3 2\n3 1 1\n') == '0 1\n'
    assert solve('10 2 1\n2 2 1\n3 2 2\n3 1 3\n3 1 3\n1 2 2\n3 3 2\n') == '8 1\n'
    assert solve('10 1 2\n1 1 2\n2 1 2\n1 3 1\n2 3 3\n3 2 2\n3 2 1\n') == '3 5\n'
    assert solve('1000000 2 3\n3 1 1\n3 1 1\n1 2 2\n3 1 1\n3 1 1\n1 1 3\n') == '0 333334\n'
    assert solve('1000000 1 3\n1 2 3\n2 1 2\n2 1 2\n1 2 3\n1 1 1\n2 3 3\n') == '999998 1\n'
    assert solve('1000000000000 1 3\n3 1 1\n3 2 1\n2 2 2\n2 2 1\n1 2 2\n1 1 3\n') == '500000000001 499999999998\n'
    assert solve('1000000000000 3 2\n2 3 3\n2 1 2\n1 1 1\n2 3 1\n1 3 3\n3 3 3\n') == '500000000001 499999999999\n'
    assert solve('1000000000000000000 2 3\n1 3 1\n2 3 3\n2 2 2\n1 2 3\n3 1 2\n2 2 2\n') == '1 500000000000000000\n'
    assert solve('999999999999999999 2 2\n2 3 2\n2 1 2\n1 3 3\n2 2 2\n1 3 2\n1 2 1\n') == '499999999999999999 0\n'
    assert solve('1000000000000000000 2 1\n3 1 2\n2 3 3\n1 2 3\n2 2 3\n1 1 3\n2 3 2\n') == '1000000000000000000 0\n'
    assert solve('1000000000000000000 3 3\n2 1 3\n1 2 3\n1 3 2\n3 2 2\n3 1 3\n3 3 1\n') == '750000000000000000 0\n'
    assert solve('1000000000000000000 3 1\n2 3 2\n2 2 1\n2 3 3\n3 3 3\n2 1 1\n1 2 1\n') == '500000000000000000 1\n'
    assert solve('478359268475263455 1 1\n3 2 3\n2 3 3\n2 1 1\n3 3 3\n2 3 3\n1 3 1\n') == '0 0\n'
    assert solve('837264528963824683 3 3\n3 1 1\n1 3 1\n1 3 1\n3 2 1\n2 3 3\n2 2 2\n') == '0 837264528963824682\n'
    assert solve('129341234876124184 1 2\n1 3 3\n1 1 2\n1 2 3\n3 1 1\n3 1 3\n3 2 3\n') == '64670617438062091 64670617438062093\n'
    assert solve('981267318925341267 3 2\n1 2 1\n3 2 2\n3 3 3\n3 2 2\n2 2 3\n2 2 1\n') == '981267318925341267 0\n'
    print('OK')

if __name__ == '__main__':
    main()
