import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1100\n') == '0\n'
    assert solve('5\n01010\n') == '1\n'
    assert solve('8\n11101111\n') == '6\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n00\n') == '2\n'
    assert solve('2\n01\n') == '0\n'
    assert solve('2\n10\n') == '0\n'
    assert solve('2\n11\n') == '2\n'
    assert solve('3\n001\n') == '1\n'
    assert solve('6\n110110\n') == '2\n'
    assert solve('7\n0000011\n') == '3\n'
    assert solve('6\n110010\n') == '0\n'
    assert solve('6\n110100\n') == '0\n'
    assert solve('3\n100\n') == '1\n'
    assert solve('6\n010111\n') == '2\n'
    assert solve('8\n01011100\n') == '0\n'
    assert solve('6\n001011\n') == '0\n'
    assert solve('7\n1110000\n') == '1\n'
    assert solve('9\n011111101\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
