import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n010000\n000001\n') == '1'
    assert solve('10\n1111100000\n0000011111\n') == '5'
    assert solve('8\n10101010\n01010101\n') == '1'
    assert solve('10\n1111100000\n1111100001\n') == '-1'
    assert solve('12\n011001010101\n111001010101\n') == '-1'
    assert solve('9\n111110000\n111100000\n') == '-1'
    assert solve('5\n10100\n01010\n') == '1'
    assert solve('10\n1010111110\n1011101101\n') == '2'
    assert solve('3\n000\n000\n') == '0'
    assert solve('5\n11011\n10111\n') == '1'
    assert solve('10\n0111101111\n0111111110\n') == '1'
    assert solve('10\n1100000100\n0010000011\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
