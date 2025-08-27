import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 2\n') == 'YES\n001\n001\n110\n'
    assert solve('3 3 3\n') == 'NO\n'
    assert solve('5 1 1\n') == 'YES\n01000\n10100\n01010\n00101\n00010\n'
    assert solve('2 1 1\n') == 'NO\n'
    assert solve('1 1 1\n') == 'YES\n0\n'
    assert solve('3 1 1\n') == 'NO\n'
    assert solve('5 2 2\n') == 'NO\n'
    assert solve('4 1 1\n') == 'YES\n0100\n1010\n0101\n0010\n'
    assert solve('4 4 1\n') == 'YES\n0000\n0000\n0000\n0000\n'
    assert solve('3 1 3\n') == 'YES\n011\n101\n110\n'
    assert solve('2 1 2\n') == 'YES\n01\n10\n'
    assert solve('6 1 1\n') == 'YES\n010000\n101000\n010100\n001010\n000101\n000010\n'
    assert solve('3 2 1\n') == 'YES\n010\n100\n000\n'
    assert solve('5 1 2\n') == 'YES\n00111\n00011\n10001\n11001\n11110\n'
    assert solve('4 1 2\n') == 'YES\n0011\n0001\n1001\n1110\n'
    assert solve('2 2 1\n') == 'YES\n00\n00\n'
    assert solve('3 3 1\n') == 'YES\n000\n000\n000\n'
    assert solve('2 2 2\n') == 'NO\n'
    assert solve('1 1 1\n') == 'YES\n0\n'
    assert solve('2 1 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
