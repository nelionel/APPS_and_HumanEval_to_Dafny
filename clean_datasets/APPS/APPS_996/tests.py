import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 3\n000\n000\n\n111\n111\n') == '2\n'
    assert solve('3 3 3\n111\n111\n111\n\n111\n111\n111\n\n111\n111\n111\n') == '19\n'
    assert solve('1 1 10\n0101010101\n') == '0\n'
    assert solve('1 1 1\n0\n') == '0\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('3 1 1\n1\n\n1\n\n1\n') == '1\n'
    assert solve('3 1 1\n1\n\n0\n\n1\n') == '0\n'
    assert solve('1 3 1\n1\n1\n1\n') == '1\n'
    assert solve('1 3 1\n1\n0\n1\n') == '0\n'
    assert solve('1 1 3\n111\n') == '1\n'
    assert solve('1 1 3\n101\n') == '0\n'
    assert solve('1 1 3\n011\n') == '0\n'
    assert solve('1 1 3\n110\n') == '0\n'
    assert solve('1 1 1\n0\n') == '0\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('1 1 100\n0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n') == '0\n'
    assert solve('1 1 100\n0000011111011101001100111010100111000100010100010110111110110011000000111111011111001111000011111010\n') == '21\n'
    assert solve('1 1 100\n1111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111\n') == '98\n'
    assert solve('1 100 1\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
