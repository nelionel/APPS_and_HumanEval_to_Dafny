import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n11\n9\n8\n') == '2\n'
    assert solve('10\n5\n6\n1\n') == '2\n'
    assert solve('2\n2\n2\n1\n') == '1\n'
    assert solve('10\n3\n3\n1\n') == '4\n'
    assert solve('10\n1\n2\n1\n') == '10\n'
    assert solve('10\n2\n3\n1\n') == '5\n'
    assert solve('9\n2\n4\n1\n') == '4\n'
    assert solve('9\n2\n2\n1\n') == '8\n'
    assert solve('9\n10\n10\n1\n') == '0\n'
    assert solve('10\n2\n2\n1\n') == '9\n'
    assert solve('1000000000000000000\n2\n10\n9\n') == '999999999999999995\n'
    assert solve('501000000000000000\n300000000000000000\n301000000000000000\n100000000000000000\n') == '2\n'
    assert solve('10\n1\n9\n8\n') == '10\n'
    assert solve('10\n8\n8\n7\n') == '3\n'
    assert solve('10\n5\n5\n1\n') == '2\n'
    assert solve('29\n3\n3\n1\n') == '14\n'
    assert solve('45\n9\n9\n8\n') == '37\n'
    assert solve('45\n9\n9\n1\n') == '5\n'
    assert solve('100\n10\n10\n9\n') == '91\n'
    assert solve('179\n10\n9\n1\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
