import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 3 2\n') == '1/3\n'
    assert solve('4 3 2 2\n') == '1/4\n'
    assert solve('3 4 2 3\n') == '1/9\n'
    assert solve('4 4 5 5\n') == '0/1\n'
    assert solve('1 1 1 1\n') == '0/1\n'
    assert solve('1000 1000 1000 1000\n') == '0/1\n'
    assert solve('125 992 14 25\n') == '10763/13888\n'
    assert solve('999 998 997 996\n') == '1/497503\n'
    assert solve('984 286 976 284\n') == '10/8733\n'
    assert solve('999 1000 1000 999\n') == '1999/1000000\n'
    assert solve('999 1000 998 999\n') == '1/998001\n'
    assert solve('1 1000 1000 1\n') == '999999/1000000\n'
    assert solve('1 999 1000 1\n') == '998999/999000\n'
    assert solve('50 80 6 3\n') == '11/16\n'
    assert solve('114 891 20 3\n') == '971/990\n'
    assert solve('10 13 75 57\n') == '27/65\n'
    assert solve('21 35 34 51\n') == '1/10\n'
    assert solve('41 95 82 30\n') == '16/19\n'
    assert solve('123 150 82 60\n') == '2/5\n'
    assert solve('100 175 164 82\n') == '5/7\n'
    print('OK')

if __name__ == '__main__':
    main()
