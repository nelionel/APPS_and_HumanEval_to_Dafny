import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1000\n111\n') == '<\n'
    assert solve('00100\n11\n') == '=\n'
    assert solve('110\n101\n') == '>\n'
    assert solve('0\n0\n') == '=\n'
    assert solve('1\n10\n') == '<\n'
    assert solve('11\n10\n') == '>\n'
    assert solve('00111\n10100\n') == '<\n'
    assert solve('00\n1\n') == '<\n'
    assert solve('01\n010\n') == '<\n'
    assert solve('111\n00\n') == '>\n'
    assert solve('1100\n11\n') == '>\n'
    assert solve('0110\n001\n') == '>\n'
    assert solve('1111\n0110\n') == '>\n'
    assert solve('01010\n0011\n') == '>\n'
    assert solve('0\n1\n') == '<\n'
    assert solve('1\n0\n') == '>\n'
    assert solve('1\n1\n') == '=\n'
    assert solve('010000100010100000100010001000001100100010110000101010000010010011001111101101001\n001011100001110101111001100110001011011100000000100111011010010011010100101011111\n') == '=\n'
    assert solve('11111001000\n1011100100\n') == '>\n'
    assert solve('1001111010001100001010001010010010100010100011101101110011110101011000010111101100111000110110110010\n01111001101111100111111001110110100101001111010001000000001001001111100101101100001101111111100111101\n') == '<\n'
    print('OK')

if __name__ == '__main__':
    main()
