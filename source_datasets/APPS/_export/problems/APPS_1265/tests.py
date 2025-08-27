import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n10\n') == 'YES\n'
    assert solve('1\n01\n') == 'NO\n'
    assert solve('000\n101\n') == 'NO\n'
    assert solve('1101\n1111\n') == 'YES\n'
    assert solve('11000001\n00000001\n') == 'YES\n'
    assert solve('01\n10\n') == 'YES\n'
    assert solve('0000\n1110\n') == 'NO\n'
    assert solve('010101\n101010\n') == 'YES\n'
    assert solve('0\n1\n') == 'NO\n'
    assert solve('1\n1\n') == 'YES\n'
    assert solve('0\n0\n') == 'YES\n'
    assert solve('1\n0\n') == 'NO\n'
    assert solve('100\n11111\n') == 'NO\n'
    assert solve('1000000000000000000000000000000000000011111111000000000000\n0111111111100000000000111111111000000000000000111111110001\n') == 'YES\n'
    assert solve('0000000000000000000000000000000000000000\n00000000000000000000000000000000000000000\n') == 'NO\n'
    assert solve('1\n1\n') == 'YES\n'
    assert solve('0\n0\n') == 'YES\n'
    assert solve('1\n0\n') == 'NO\n'
    assert solve('10\n00\n') == 'NO\n'
    assert solve('11\n00\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
