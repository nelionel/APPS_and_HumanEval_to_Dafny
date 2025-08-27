import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1\n') == '0\n'
    assert solve('1 2 1\n') == '666666672\n'
    assert solve('6 5 7\n') == '0\n'
    assert solve('12 12 24\n') == '0\n'
    assert solve('20 12 32\n') == '0\n'
    assert solve('21 32 10\n') == '683999264\n'
    assert solve('30 12 20\n') == '0\n'
    assert solve('23 22 14\n') == '232993157\n'
    assert solve('589 505 50\n') == '488424469\n'
    assert solve('499 599 100\n') == '351473179\n'
    assert solve('40000 40000 40000\n') == '0\n'
    assert solve('40000 40000 4000\n') == '252698087\n'
    assert solve('4346 1611 880\n') == '637045115\n'
    assert solve('546 1895 4881\n') == '0\n'
    assert solve('4138 4245 30\n') == '105072868\n'
    assert solve('1454 4484 2579\n') == '84820391\n'
    assert solve('532 1670 830\n') == '89538673\n'
    assert solve('4066 1109 4375\n') == '0\n'
    assert solve('1910 3945 1026\n') == '897761503\n'
    assert solve('298 282 2458\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
