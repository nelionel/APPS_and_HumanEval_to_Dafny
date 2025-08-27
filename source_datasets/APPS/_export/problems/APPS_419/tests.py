import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100000000\n') == '4\n'
    assert solve('101\n') == '2\n'
    assert solve('10100\n') == '3\n'
    assert solve('1111010010000101100100001110011101111\n') == '19\n'
    assert solve('11110010110000101001001101010111110101101111001000100100101111011\n') == '33\n'
    assert solve('0\n') == '0\n'
    assert solve('10000\n') == '2\n'
    assert solve('1000010011100010111000001101000011001010011101011001101100000001011011000000101101101011101111011011\n') == '50\n'
    assert solve('1000\n') == '2\n'
    assert solve('1\n') == '0\n'
    assert solve('1110001001\n') == '5\n'
    assert solve('11010011011\n') == '6\n'
    assert solve('1010111110011010101111001\n') == '13\n'
    assert solve('1000000000000000000000000000000000000000000\n') == '21\n'
    assert solve('100000000000000000000000000000000000000000000000000000000\n') == '28\n'
    assert solve('1000000000000000000000000000000000000000000000000\n') == '24\n'
    assert solve('10000000000000000000000000000000000000000\n') == '20\n'
    assert solve('10000000000000000000000000000000000000000000000000000\n') == '26\n'
    assert solve('100000000000000000000000000000000000000000000\n') == '22\n'
    assert solve('101011000111000110001101101011100011001111001110010010000101100111100101001101111101111001010\n') == '47\n'
    print('OK')

if __name__ == '__main__':
    main()
