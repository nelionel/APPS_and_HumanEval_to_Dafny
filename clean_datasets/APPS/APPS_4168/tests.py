import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('-9\n') == '1011\n'
    assert solve('123456789\n') == '11000101011001101110100010101\n'
    assert solve('0\n') == '0\n'
    assert solve('-84\n') == '11111100\n'
    assert solve('-60\n') == '11000100\n'
    assert solve('-41\n') == '101011\n'
    assert solve('-100\n') == '11101100\n'
    assert solve('8\n') == '11000\n'
    assert solve('586260100\n') == '1100111001101101110001110000100\n'
    assert solve('-192321079\n') == '110101100111101011111011011001\n'
    assert solve('95834122\n') == '11010110010100101000000011110\n'
    assert solve('802780784\n') == '1110000001011101000101110110000\n'
    assert solve('418379342\n') == '1101001001100000000101001010010\n'
    assert solve('-790013317\n') == '11010001001111101010111110001111\n'
    assert solve('-445130206\n') == '111010100010000010111001100110\n'
    assert solve('189801569\n') == '11111010100000110010110100001\n'
    assert solve('1000000000\n') == '1001100111011111101111000000000\n'
    assert solve('-1000000000\n') == '11000101101001010100101000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
