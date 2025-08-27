import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n0111\n0001\n') == 'First\n'
    assert solve('3\n110110\n001001\n') == 'First\n'
    assert solve('3\n111000\n000111\n') == 'Draw\n'
    assert solve('4\n01010110\n00101101\n') == 'First\n'
    assert solve('4\n01100000\n10010011\n') == 'Second\n'
    assert solve('4\n10001001\n10101101\n') == 'Draw\n'
    assert solve('3\n000000\n000100\n') == 'Draw\n'
    assert solve('2\n0000\n1110\n') == 'Second\n'
    assert solve('4\n11111111\n10100110\n') == 'First\n'
    assert solve('4\n10100111\n11011000\n') == 'First\n'
    assert solve('4\n00101011\n11110100\n') == 'Draw\n'
    assert solve('4\n11000011\n00111100\n') == 'Draw\n'
    assert solve('4\n11101111\n01000110\n') == 'First\n'
    assert solve('4\n01110111\n00101110\n') == 'First\n'
    assert solve('4\n11011111\n10110110\n') == 'First\n'
    assert solve('4\n01101010\n11111110\n') == 'Second\n'
    assert solve('4\n01111111\n10011001\n') == 'First\n'
    assert solve('4\n01010100\n10011111\n') == 'Second\n'
    assert solve('4\n01111011\n01001011\n') == 'First\n'
    assert solve('4\n11011010\n11011001\n') == 'Draw\n'
    print('OK')

if __name__ == '__main__':
    main()
