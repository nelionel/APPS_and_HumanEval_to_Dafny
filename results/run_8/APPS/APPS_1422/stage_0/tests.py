import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0000000101\n3\n') == 'YES\n8 10 8\n'
    assert solve('1000000000\n2\n') == 'NO\n'
    assert solve('1000000000\n1\n') == 'YES\n1\n'
    assert solve('1001100000\n11\n') == 'NO\n'
    assert solve('0100000001\n10\n') == 'NO\n'
    assert solve('0110110000\n12\n') == 'YES\n5 6 5 6 5 6 5 6 5 3 6 5\n'
    assert solve('0111100111\n32\n') == 'YES\n9 10 9 10 9 10 9 10 9 10 9 10 9 10 9 10 9 8 10 9 10 9 10 9 10 9 10 9 10 9 8 10\n'
    assert solve('0000001100\n52\n') == 'NO\n'
    assert solve('0000000000\n1\n') == 'NO\n'
    assert solve('0000000001\n1\n') == 'YES\n10\n'
    assert solve('0000010000\n2\n') == 'NO\n'
    assert solve('1100000000\n3\n') == 'NO\n'
    assert solve('1110010000\n1000\n') == 'NO\n'
    assert solve('1101000001\n1000\n') == 'NO\n'
    assert solve('1110000000\n4\n') == 'YES\n2 3 2 3\n'
    assert solve('1011000000\n6\n') == 'YES\n3 4 3 4 3 4\n'
    assert solve('1000000011\n18\n') == 'YES\n9 10 9 10 9 10 9 10 9 10 9 10 9 10 9 10 9 10\n'
    assert solve('0000000101\n4\n') == 'YES\n8 10 8 10\n'
    print('OK')

if __name__ == '__main__':
    main()
