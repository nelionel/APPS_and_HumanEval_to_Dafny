import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n100 98\n42 32\n1000000000000000000 1\n41 40\n') == 'YES\nYES\nYES\nNO\n'
    assert solve('1\n1383 1382\n') == 'NO\n'
    assert solve('1\n3049 3047\n') == 'YES\n'
    assert solve('69\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n') == 'NO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\n'
    assert solve('1\n6442450948 2147483651\n') == 'YES\n'
    assert solve('1\n1000006000010 1\n') == 'YES\n'
    assert solve('1\n4294967300 3\n') == 'YES\n'
    assert solve('1\n1125899906842626 1\n') == 'YES\n'
    assert solve('1\n4294967298 1\n') == 'YES\n'
    assert solve('1\n200 100\n') == 'YES\n'
    assert solve('1\n300 200\n') == 'YES\n'
    assert solve('1\n100000000064 1\n') == 'YES\n'
    assert solve('1\n400 200\n') == 'YES\n'
    assert solve('1\n500 200\n') == 'YES\n'
    assert solve('1\n600 200\n') == 'YES\n'
    assert solve('1\n1000000000000 102351835135\n') == 'YES\n'
    assert solve('1\n400 300\n') == 'YES\n'
    assert solve('1\n20000000015 10000000007\n') == 'YES\n'
    assert solve('1\n6442450943 2147483646\n') == 'YES\n'
    assert solve('1\n4294967299 2\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
