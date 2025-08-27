import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1\n'
    assert solve('5\n') == '2\n'
    assert solve('7\n') == '2\n'
    assert solve('11\n') == '4\n'
    assert solve('17\n') == '8\n'
    assert solve('19\n') == '6\n'
    assert solve('1583\n') == '672\n'
    assert solve('997\n') == '328\n'
    assert solve('2\n') == '1\n'
    assert solve('1987\n') == '660\n'
    assert solve('1993\n') == '656\n'
    assert solve('1997\n') == '996\n'
    assert solve('1999\n') == '648\n'
    assert solve('1297\n') == '432\n'
    assert solve('163\n') == '54\n'
    assert solve('1259\n') == '576\n'
    assert solve('821\n') == '320\n'
    assert solve('29\n') == '12\n'
    assert solve('43\n') == '12\n'
    assert solve('1949\n') == '972\n'
    print('OK')

if __name__ == '__main__':
    main()
