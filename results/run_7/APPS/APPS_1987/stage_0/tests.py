import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 1\n011\n') == '8\n'
    assert solve('4 7 2\n1101\n') == '18\n'
    assert solve('1 2 2\n1\n') == '2\n'
    assert solve('2 3 10\n01\n') == '13\n'
    assert solve('5 10 3\n11100\n') == '35\n'
    assert solve('10 2 2\n1111101111\n') == '20\n'
    assert solve('20 3 13\n01111110011111010101\n') == '120\n'
    assert solve('50 13 44\n11101110100110111100010110001111001001110010111011\n') == '1270\n'
    assert solve('100 1000 1000\n0000010100101100110100101111001111111111100101111100111011110001011110110111111010000000101000111000\n') == '100000\n'
    print('OK')

if __name__ == '__main__':
    main()
