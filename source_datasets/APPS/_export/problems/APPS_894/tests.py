import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 5\n') == '0 15 15 0\n'
    assert solve('-10 5\n') == '-15 0 0 15\n'
    assert solve('20 -10\n') == '0 -30 30 0\n'
    assert solve('-10 -1000000000\n') == '-1000000010 0 0 -1000000010\n'
    assert solve('-1000000000 -1000000000\n') == '-2000000000 0 0 -2000000000\n'
    assert solve('1000000000 1000000000\n') == '0 2000000000 2000000000 0\n'
    assert solve('-123131 3123141\n') == '-3246272 0 0 3246272\n'
    assert solve('-23423 -243242423\n') == '-243265846 0 0 -243265846\n'
    assert solve('123112 4560954\n') == '0 4684066 4684066 0\n'
    assert solve('1321 -23131\n') == '0 -24452 24452 0\n'
    assert solve('1000000000 999999999\n') == '0 1999999999 1999999999 0\n'
    assert solve('54543 432423\n') == '0 486966 486966 0\n'
    assert solve('1 1\n') == '0 2 2 0\n'
    assert solve('-1 -1\n') == '-2 0 0 -2\n'
    assert solve('-1 1\n') == '-2 0 0 2\n'
    assert solve('1 -1\n') == '0 -2 2 0\n'
    assert solve('42 -2\n') == '0 -44 44 0\n'
    assert solve('2 -435\n') == '0 -437 437 0\n'
    assert solve('76 -76\n') == '0 -152 152 0\n'
    assert solve('1000000000 1\n') == '0 1000000001 1000000001 0\n'
    print('OK')

if __name__ == '__main__':
    main()
