import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n00100\n') == '3\n'
    assert solve('6 1\n000000\n') == '21\n'
    assert solve('4 1\n0011\n') == '4\n'
    assert solve('12 6\n000010000100\n') == '15\n'
    assert solve('5 1\n01010\n') == '6\n'
    assert solve('5 4\n10000\n') == '1\n'
    assert solve('9 2\n010111110\n') == '9\n'
    assert solve('10 1\n0011100011\n') == '25\n'
    assert solve('14 2\n00001101011000\n') == '37\n'
    assert solve('5 3\n10011\n') == '4\n'
    assert solve('15 3\n111111101111111\n') == '18\n'
    assert solve('18 11\n110111111111111111\n') == '7\n'
    assert solve('14 5\n00001000110000\n') == '14\n'
    assert solve('10 8\n1011100101\n') == '3\n'
    assert solve('11 6\n00000000000\n') == '66\n'
    assert solve('12 10\n100000110010\n') == '7\n'
    assert solve('15 6\n111111011110110\n') == '10\n'
    assert solve('20 10\n01101111111111111111\n') == '10\n'
    assert solve('100 5\n1101111111111111111100111111111101110011111111101101111111111101111001011001111100101110111111100110\n') == '486\n'
    assert solve('200 10\n10000010101010110011110010100010010000001100101111011001010010001101001011111110011010111101000101011110101001001101101011010011100000100101000010110111000110000010101110110000110000100000101110111100\n') == '989\n'
    print('OK')

if __name__ == '__main__':
    main()
