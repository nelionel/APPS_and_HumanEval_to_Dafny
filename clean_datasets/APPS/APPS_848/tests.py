import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '3\n1 2\n2 3\n3 1\n'
    assert solve('7 3\n') == '21\n1 2\n1 3\n1 4\n2 3\n2 4\n2 5\n3 4\n3 5\n3 6\n4 5\n4 6\n4 7\n5 6\n5 7\n5 1\n6 7\n6 1\n6 2\n7 1\n7 2\n7 3\n'
    assert solve('4 1\n') == '4\n1 2\n2 3\n3 4\n4 1\n'
    assert solve('5 2\n') == '10\n1 2\n1 3\n2 3\n2 4\n3 4\n3 5\n4 5\n4 1\n5 1\n5 2\n'
    assert solve('5 2\n') == '10\n1 2\n1 3\n2 3\n2 4\n3 4\n3 5\n4 5\n4 1\n5 1\n5 2\n'
    assert solve('11 6\n') == '-1\n'
    assert solve('11 5\n') == '55\n1 2\n1 3\n1 4\n1 5\n1 6\n2 3\n2 4\n2 5\n2 6\n2 7\n3 4\n3 5\n3 6\n3 7\n3 8\n4 5\n4 6\n4 7\n4 8\n4 9\n5 6\n5 7\n5 8\n5 9\n5 10\n6 7\n6 8\n6 9\n6 10\n6 11\n7 8\n7 9\n7 10\n7 11\n7 1\n8 9\n8 10\n8 11\n8 1\n8 2\n9 10\n9 11\n9 1\n9 2\n9 3\n10 11\n10 1\n10 2\n10 3\n10 4\n11 1\n11 2\n11 3\n11 4\n11 5\n'
    assert solve('1 1\n') == '-1\n'
    assert solve('2 1\n') == '-1\n'
    assert solve('3 1\n') == '3\n1 2\n2 3\n3 1\n'
    assert solve('1 2\n') == '-1\n'
    assert solve('2 2\n') == '-1\n'
    assert solve('3 2\n') == '-1\n'
    assert solve('775 388\n') == '-1\n'
    assert solve('648 581\n') == '-1\n'
    assert solve('609 305\n') == '-1\n'
    assert solve('197 182\n') == '-1\n'
    assert solve('47 24\n') == '-1\n'
    assert solve('947 868\n') == '-1\n'
    assert solve('445 223\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
