import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve("5\nIAO'15\nIAO'2015\nIAO'1\nIAO'9\nIAO'0\n") == '2015\n12015\n1991\n1989\n1990\n'
    assert solve("4\nIAO'9\nIAO'99\nIAO'999\nIAO'9999\n") == '1989\n1999\n2999\n9999\n'
    assert solve("1\nIAO'111110\n") == '1111110\n'
    assert solve("2\nIAO'0\nIAO'00\n") == '1990\n2000\n'
    assert solve("1\nIAO'111111\n") == '1111111\n'
    assert solve("1\nIAO'111111111\n") == '1111111111\n'
    assert solve("1\nIAO'001\n") == '3001\n'
    assert solve("1\nIAO'2000\n") == '12000\n'
    assert solve("1\nIAO'11109999\n") == '111109999\n'
    assert solve("1\nIAO'11111\n") == '111111\n'
    assert solve("1\nIAO'100000\n") == '1100000\n'
    assert solve("1\nIAO'18999990\n") == '18999990\n'
    assert solve("1\nIAO'113098\n") == '1113098\n'
    assert solve("1\nIAO'111122\n") == '1111122\n'
    assert solve("1\nIAO'1110222\n") == '11110222\n'
    assert solve("1\nIAO'11133333\n") == '11133333\n'
    assert solve("1\nIAO'000000000\n") == '1000000000\n'
    assert solve("4\nIAO'3098\nIAO'99\nIAO'999\nIAO'9999\n") == '13098\n1999\n2999\n9999\n'
    assert solve("1\nIAO'11100000\n") == '111100000\n'
    assert solve("2\nIAO'15\nIAO'15\n") == '2015\n2015\n'
    print('OK')

if __name__ == '__main__':
    main()
