import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n3 12 18\n2 6 5 3 3\n') == 'YES\n3 4\n'
    assert solve('4 2\n1 5 17 19\n4 5\n') == 'NO\n'
    assert solve('4 2\n1 5 17 19\n2 1\n') == 'YES\n1 1\n'
    assert solve('2 1\n2 8\n1\n') == 'YES\n2 1\n'
    assert solve('2 1\n1 999999998000000002\n999999999\n') == 'YES\n1 1\n'
    assert solve('2 1\n500000000000000000 1000000000000000000\n567567\n') == 'NO\n'
    assert solve('2 1\n10000000000 20000000000\n10000000000\n') == 'YES\n10000000000 1\n'
    assert solve('2 1\n1 1000000000000000000\n100000000000000007\n') == 'NO\n'
    assert solve('2 1\n1 1000000000000000000\n5\n') == 'NO\n'
    assert solve('3 1\n7 21 105\n84\n') == 'NO\n'
    assert solve('2 1\n10 20\n5\n') == 'YES\n10 1\n'
    assert solve('2 1\n6 16\n2\n') == 'YES\n6 1\n'
    assert solve('2 1\n10 15\n9\n') == 'NO\n'
    assert solve('2 1\n1 7\n2\n') == 'YES\n1 1\n'
    assert solve('2 1\n5 11\n4\n') == 'NO\n'
    assert solve('3 4\n4 25 53\n7 4 7 4\n') == 'YES\n4 1\n'
    assert solve('4 3\n6 8 88 91\n10 5 2\n') == 'NO\n'
    assert solve('4 4\n8 260 323 327\n9 7 4 1\n') == 'YES\n8 4\n'
    assert solve('2 1\n7 8\n1\n') == 'YES\n7 1\n'
    assert solve('5 3\n10 15 135 140 146\n5 6 8\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
