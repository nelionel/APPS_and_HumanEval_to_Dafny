import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0010100\n') == '3\n1 1\n5 2 3 4 5 6\n1 7\n'
    assert solve('111\n') == '-1\n'
    assert solve('0\n') == '1\n1 1\n'
    assert solve('1\n') == '-1\n'
    assert solve('0101010101\n') == '-1\n'
    assert solve('010100001\n') == '-1\n'
    assert solve('000111000\n') == '3\n3 1 6 7\n3 2 5 8\n3 3 4 9\n'
    assert solve('0101001000\n') == '4\n5 1 2 3 4 5\n3 6 7 8\n1 9\n1 10\n'
    assert solve('0000001000\n') == '8\n1 1\n1 2\n1 3\n1 4\n1 5\n3 6 7 8\n1 9\n1 10\n'
    assert solve('0101\n') == '-1\n'
    assert solve('000101110\n') == '-1\n'
    assert solve('010101010\n') == '1\n9 1 2 3 4 5 6 7 8 9\n'
    assert solve('0101001010\n') == '2\n5 1 2 3 4 5\n5 6 7 8 9 10\n'
    assert solve('0100101100\n') == '2\n5 1 2 3 8 9\n5 4 5 6 7 10\n'
    assert solve('0110100000\n') == '-1\n'
    assert solve('0000000000\n') == '10\n1 1\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n1 9\n1 10\n'
    assert solve('1111111111\n') == '-1\n'
    assert solve('0010101100\n') == '2\n3 1 8 9\n7 2 3 4 5 6 7 10\n'
    assert solve('1010000\n') == '-1\n'
    assert solve('0001110\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
