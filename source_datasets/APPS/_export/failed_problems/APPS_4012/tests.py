import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n1 2 3\n123 321 456\n5 10 15\n15 18 21\n100 100 101\n1 22 29\n3 19 38\n6 30 46\n') == '1\n1 1 3\n102\n114 228 456\n4\n4 8 16\n6\n18 18 18\n1\n100 100 100\n7\n1 22 22\n2\n1 19 38\n8\n6 24 48\n'
    assert solve('1\n137 10000 10000\n') == '2\n137 10001 10001\n'
    assert solve('1\n1 137 10000\n') == '1\n1 137 10001\n'
    assert solve('1\n73 10000 10000\n') == '2\n73 10001 10001\n'
    assert solve('1\n1667 3334 10000\n') == '2\n1667 3334 10002\n'
    assert solve('1\n256 4096 10000\n') == '779\n257 3341 10023\n'
    assert solve('1\n1 1667 10000\n') == '2\n1 1667 10002\n'
    assert solve('2\n1 137 10000\n1 1429 10000\n') == '1\n1 137 10001\n3\n1 1429 10003\n'
    assert solve('1\n1667 10000 10000\n') == '4\n1667 10002 10002\n'
    assert solve('1\n667 10000 10000\n') == '10\n667 10005 10005\n'
    assert solve('1\n1 1000 1000\n') == '0\n1 1000 1000\n'
    assert solve('1\n3334 3334 10000\n') == '2\n3334 3334 10002\n'
    assert solve('1\n137 137 10000\n') == '1\n137 137 10001\n'
    assert solve('1\n73 73 10000\n') == '1\n73 73 10001\n'
    assert solve('1\n3334 3335 10000\n') == '3\n3334 3334 10002\n'
    assert solve('1\n152 912 10000\n') == '32\n152 912 10032\n'
    assert solve('1\n3340 3340 10000\n') == '14\n3334 3334 10002\n'
    assert solve('1\n137 139 10000\n') == '3\n137 137 10001\n'
    assert solve('1\n1429 1429 10000\n') == '3\n1429 1429 10003\n'
    assert solve('2\n3334 3334 10000\n73 10000 10000\n') == '2\n3334 3334 10002\n2\n73 10001 10001\n'
    print('OK')

if __name__ == '__main__':
    main()
