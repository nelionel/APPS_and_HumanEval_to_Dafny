import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n6 10\n010010\n5 3\n10101\n1 0\n0\n2 0\n01\n') == '3\n0\n1\n-1\n'
    assert solve('2\n1 -548706795\n0\n1 -735838406\n1\n') == '0\n1\n'
    assert solve('1\n5 5\n00000\n') == '1\n'
    assert solve('19\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n1 1\n1\n') == '0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n'
    assert solve('1\n3 0\n011\n') == '3\n'
    assert solve('1\n20 6\n00000000000111111111\n') == '6\n'
    assert solve('1\n11 3\n00000111111\n') == '5\n'
    assert solve('1\n3 0\n101\n') == '2\n'
    assert solve('1\n7 -2\n1110000\n') == '3\n'
    assert solve('1\n5 0\n10010\n') == '4\n'
    assert solve('1\n6 -2\n111100\n') == '2\n'
    assert solve('1\n9 0\n000111010\n') == '3\n'
    assert solve('4\n5 1\n01010\n5 3\n00010\n15 0\n010101010010101\n10 0\n0000011111\n') == '5\n2\n5\n-1\n'
    assert solve('1\n5 1\n00011\n') == '2\n'
    assert solve('1\n6 0\n111111\n') == '1\n'
    assert solve('1\n1 -1\n1\n') == '1\n'
    assert solve('1\n5 1\n10010\n') == '5\n'
    assert solve('1\n9 -1\n011110001\n') == '6\n'
    assert solve('1\n3 1\n011\n') == '1\n'
    assert solve('1\n5 0\n01010\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
