import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('110\n2\n') == '3\n'
    assert solve('111111011\n2\n') == '169\n'
    assert solve('100011110011110110100\n7\n') == '0\n'
    assert solve('110100110\n0\n') == '1\n'
    assert solve('10000000000000000000000000000000000000000000\n2\n') == '79284496\n'
    assert solve('100000000000000000000100000000000010100100001001000010011101010\n3\n') == '35190061\n'
    assert solve('101010110000\n3\n') == '1563\n'
    assert solve('11010110000\n3\n') == '1001\n'
    assert solve('100\n6\n') == '0\n'
    assert solve('100100100100\n5\n') == '0\n'
    assert solve('10000000000\n4\n') == '120\n'
    assert solve('10\n868\n') == '0\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('10\n0\n') == '1\n'
    assert solve('101110011101100100010010101001010111001\n8\n') == '0\n'
    assert solve('1111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111\n10\n') == '0\n'
    assert solve('10000000000000000000000000000\n1\n') == '28\n'
    assert solve('111111111111111111111111111111111111\n2\n') == '338250841\n'
    assert solve('10010110001111110001100000110111010011010110100111100010001011000011000011000100011010000000000110110010111111\n2\n') == '678359035\n'
    print('OK')

if __name__ == '__main__':
    main()
