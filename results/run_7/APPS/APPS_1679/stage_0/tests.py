import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n111\n') == '3\n'
    assert solve('9\n110011101\n') == '2031\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('3\n100\n') == '100\n'
    assert solve('5\n10001\n') == '1001\n'
    assert solve('14\n11001100011000\n') == '202002000\n'
    assert solve('31\n1000011111111100011110111111111\n') == '100090049\n'
    assert solve('53\n10110111011110111110111111011111110111111110111111111\n') == '123456789\n'
    assert solve('89\n11111111101111111110111111111011111111101111111110111111111011111111101111111110111111111\n') == '999999999\n'
    assert solve('10\n1000000000\n') == '1000000000\n'
    assert solve('2\n10\n') == '10\n'
    assert solve('4\n1110\n') == '30\n'
    assert solve('8\n10101010\n') == '11110\n'
    print('OK')

if __name__ == '__main__':
    main()
