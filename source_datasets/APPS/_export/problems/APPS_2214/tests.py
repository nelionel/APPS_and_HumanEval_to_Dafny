import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n101\n001\n110\n') == '2'
    assert solve('7 15\n000100001010010\n100111010110001\n101101111100100\n010000111111010\n111010010100001\n000011001111101\n111111011010011\n') == '-1'
    assert solve('1 1\n0\n') == '0'
    assert solve('1 1\n1\n') == '0'
    assert solve('2 58\n1100001110010010100001000000000110110001101001100010101110\n1110110010101111001110010001100010001010100011111110110100\n') == '27'
    assert solve('4 4\n1100\n0011\n1100\n0011\n') == '-1'
    print('OK')

if __name__ == '__main__':
    main()
