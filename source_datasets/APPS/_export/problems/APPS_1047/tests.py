import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n') == '9\n1 1 1 1 1 1 1 1 1 \n'
    assert solve('32\n') == '3\n10 11 11 \n'
    assert solve('1\n') == '1\n1 \n'
    assert solve('415\n') == '5\n1 101 101 101 111 \n'
    assert solve('10011\n') == '1\n10011 \n'
    assert solve('10201\n') == '2\n100 10101 \n'
    assert solve('314159\n') == '9\n1 1 1 1 11 1011 101011 101011 111111 \n'
    assert solve('999999\n') == '9\n111111 111111 111111 111111 111111 111111 111111 111111 111111 \n'
    assert solve('2\n') == '2\n1 1 \n'
    assert solve('10\n') == '1\n10 \n'
    assert solve('21\n') == '2\n10 11 \n'
    assert solve('98\n') == '9\n10 11 11 11 11 11 11 11 11 \n'
    assert solve('102030\n') == '3\n10 1010 101010 \n'
    assert solve('909090\n') == '9\n101010 101010 101010 101010 101010 101010 101010 101010 101010 \n'
    assert solve('909823\n') == '9\n101000 101100 101100 101100 101100 101100 101101 101111 101111 \n'
    assert solve('1000000\n') == '1\n1000000 \n'
    assert solve('111111\n') == '1\n111111 \n'
    assert solve('123456\n') == '6\n1 11 111 1111 11111 111111 \n'
    assert solve('987654\n') == '9\n100000 110000 111000 111100 111110 111111 111111 111111 111111 \n'
    assert solve('908172\n') == '9\n100000 101000 101010 101010 101010 101010 101010 101011 101111 \n'
    print('OK')

if __name__ == '__main__':
    main()
