import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1 4\n1010\n') == '1'
    assert solve('5 5 2\n10110\n') == '0'
    assert solve('10 9 5\n1011111001\n') == '1'
    assert solve('7 3 7\n1110111\n') == '0'
    assert solve('1 1 1\n1\n') == '0'
    assert solve('10 3 3\n1001011011\n') == '0'
    assert solve('1 1 1\n0\n') == '0'
    assert solve('10 5 8\n1000001110\n') == '1'
    assert solve('10 1 10\n0000011111\n') == '1'
    assert solve('4 1 4\n0011\n') == '1'
    assert solve('10 3 7\n0000011111\n') == '1'
    assert solve('5 1 5\n11010\n') == '1'
    assert solve('6 1 6\n111000\n') == '1'
    assert solve('2 1 2\n01\n') == '1'
    assert solve('10 10 1\n0000011111\n') == '1'
    assert solve('6 1 6\n000111\n') == '1'
    assert solve('10 2 10\n0000011111\n') == '1'
    assert solve('8 1 8\n11110000\n') == '1'
    assert solve('6 1 5\n100000\n') == '1'
    assert solve('16 4 12\n0000000011111111\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
