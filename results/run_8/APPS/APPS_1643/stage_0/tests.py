import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('110\n') == '010\n'
    assert solve('010\n') == '010\n'
    assert solve('0001111\n') == '0000000\n'
    assert solve('0111001100111011101000\n') == '0011001100001011101000\n'
    assert solve('0\n') == '0\n'
    assert solve('1\n') == '0\n'
    assert solve('0000000000000000\n') == '0000000000000000\n'
    assert solve('0100000001000001\n') == '0100000001000000\n'
    assert solve('0000100010001110\n') == '0000100010000010\n'
    assert solve('1001101000001101\n') == '1001101000000100\n'
    assert solve('0010000110000100\n') == '0010000110000100\n'
    assert solve('1111101000110110\n') == '0011101000010010\n'
    assert solve('1111111111111010\n') == '0000000000001010\n'
    assert solve('1111111111111111\n') == '0000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
