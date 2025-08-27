import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n9840 9920\n9860 9980\n9930 10020\n10040 10090\n') == '1110\n1100\n'
    assert solve('4\n9900 9850\n9940 9930\n10000 10020\n10060 10110\n') == '1100\n1100\n'
    assert solve('1\n1 2\n') == '1\n0\n'
    assert solve('1\n2 1\n') == '0\n1\n'
    assert solve('2\n1 2\n3 4\n') == '10\n10\n'
    assert solve('2\n3 1\n4 2\n') == '10\n11\n'
    assert solve('3\n1 3\n2 5\n4 6\n') == '110\n100\n'
    assert solve('3\n2 1\n4 3\n5 6\n') == '100\n110\n'
    assert solve('3\n1 4\n2 5\n3 6\n') == '111\n100\n'
    assert solve('4\n5 1\n6 2\n7 3\n8 4\n') == '1100\n1111\n'
    assert solve('2\n1 2\n4 3\n') == '10\n10\n'
    assert solve('3\n1 2\n3 5\n4 6\n') == '110\n100\n'
    assert solve('3\n1 2\n3 4\n5 6\n') == '110\n100\n'
    assert solve('3\n1 3\n2 4\n5 6\n') == '110\n100\n'
    assert solve('3\n1 3\n2 4\n6 5\n') == '110\n100\n'
    assert solve('3\n2 1\n3 4\n6 5\n') == '110\n100\n'
    assert solve('3\n1 2\n4 3\n6 5\n') == '100\n110\n'
    assert solve('3\n2 1\n3 5\n4 6\n') == '110\n100\n'
    assert solve('4\n1 4\n2 5\n3 6\n8 7\n') == '1110\n1100\n'
    assert solve('4\n1 3\n2 4\n7 5\n8 6\n') == '1100\n1100\n'
    print('OK')

if __name__ == '__main__':
    main()
