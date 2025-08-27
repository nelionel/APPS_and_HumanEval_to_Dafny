import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1\n0\n3\n1110\n100110\n010101\n2\n11111\n000001\n2\n001\n11100111\n') == '1\n2\n2\n2\n'
    assert solve('1\n4\n0001000\n00000\n00000\n00000\n') == '4\n'
    assert solve('1\n33\n10\n1\n1\n1\n1\n1\n1\n1\n1\n1\n0\n0\n1\n1\n1\n1\n1\n0\n0\n0\n1\n1\n1\n1\n0\n1\n1\n1\n1\n0\n0\n1\n10\n') == '33\n'
    assert solve('1\n4\n0\n1\n1\n0\n') == '4\n'
    assert solve('1\n3\n1\n1000\n111110\n') == '3\n'
    assert solve('11\n4\n0\n1\n1\n0\n2\n0001000\n0000000000000\n2\n1\n0\n1\n1\n1\n0\n2\n11\n00\n2\n111\n000\n2\n111\n00\n2\n00\n111\n2\n11111\n00\n2\n00000100000\n000\n') == '4\n2\n2\n1\n1\n2\n2\n2\n2\n2\n2\n'
    assert solve('1\n3\n0\n0110\n1\n') == '3\n'
    assert solve('1\n5\n0100\n10\n01\n10\n111\n') == '5\n'
    assert solve('1\n3\n111111000000\n1\n0\n') == '3\n'
    assert solve('1\n4\n110101\n0\n101100101101010100111001011111001111100010111010\n01001100011111100\n') == '4\n'
    assert solve('1\n3\n1\n0111101111000000110001110101\n10001111001101011000001110000101101110001111\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
