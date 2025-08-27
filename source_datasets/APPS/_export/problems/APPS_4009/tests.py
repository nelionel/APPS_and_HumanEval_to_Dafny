import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 5 2\n11010100101\n') == '1\n'
    assert solve('11 5 1\n11010100101\n') == '3\n'
    assert solve('2 1 0\n10\n') == '1\n'
    assert solve('11 5 2\n11010000101\n') == '1\n'
    assert solve('11 5 0\n11010011001\n') == '2\n'
    assert solve('7 3 0\n1100101\n') == '1\n'
    assert solve('7 5 2\n1000100\n') == '0\n'
    assert solve('4 2 1\n1011\n') == '1\n'
    assert solve('100 89 33\n1011000100000110011111000100001000000000010110100111101110111011010001010110110011010110101101111101\n') == '47\n'
    assert solve('3 1 0\n100\n') == '1\n'
    assert solve('5 1 0\n10001\n') == '0\n'
    assert solve('11 5 2\n10000000000\n') == '1\n'
    assert solve('5 3 2\n10100\n') == '0\n'
    assert solve('13 10 0\n1000001101100\n') == '5\n'
    assert solve('8 5 2\n10000010\n') == '2\n'
    assert solve('9 3 2\n100010101\n') == '1\n'
    assert solve('8 3 1\n10000000\n') == '1\n'
    assert solve('5 3 2\n10111\n') == '2\n'
    assert solve('12 5 2\n100000000100\n') == '0\n'
    assert solve('5 3 0\n10000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
