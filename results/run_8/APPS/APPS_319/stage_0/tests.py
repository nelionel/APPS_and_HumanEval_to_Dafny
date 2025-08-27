import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\n10101\n01000\n00111\n10000\n') == 'YES\n'
    assert solve('4 5\n10100\n01000\n00110\n00101\n') == 'NO\n'
    assert solve('1 5\n11111\n') == 'NO\n'
    assert solve('10 1\n1\n0\n0\n0\n0\n0\n0\n0\n0\n1\n') == 'YES\n'
    assert solve('1 1\n1\n') == 'NO\n'
    assert solve('3 4\n1010\n0100\n1101\n') == 'YES\n'
    assert solve('2 5\n10101\n11111\n') == 'YES\n'
    assert solve('5 5\n10000\n11000\n11100\n11110\n11111\n') == 'YES\n'
    assert solve('2 5\n10000\n11111\n') == 'YES\n'
    assert solve('4 5\n01000\n10100\n00010\n10101\n') == 'YES\n'
    assert solve('2 2\n10\n11\n') == 'YES\n'
    assert solve('2 5\n00100\n11111\n') == 'YES\n'
    assert solve('4 5\n00000\n11000\n00110\n00011\n') == 'YES\n'
    assert solve('4 3\n000\n010\n001\n100\n') == 'YES\n'
    assert solve('4 5\n10000\n10101\n01000\n00111\n') == 'YES\n'
    assert solve('4 5\n10000\n01000\n10101\n00111\n') == 'YES\n'
    assert solve('2 2\n01\n11\n') == 'YES\n'
    assert solve('3 3\n010\n101\n000\n') == 'YES\n'
    assert solve('2 2\n11\n00\n') == 'YES\n'
    assert solve('3 5\n10110\n11000\n00111\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
