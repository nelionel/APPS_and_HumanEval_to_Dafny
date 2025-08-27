import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 2 10\n2 3 5\n') == '2\n1 2 5\n1 3 5\n'
    assert solve('3 3\n1 2 10\n2 3 15\n3 1 10\n') == '1\n2 3 5\n'
    assert solve('4 2\n1 2 12\n3 4 8\n') == '2\n1 2 12\n3 4 8\n'
    assert solve('3 4\n2 3 1\n2 3 2\n2 3 4\n2 3 8\n') == '1\n2 3 15\n'
    assert solve('1 0\n') == '0\n'
    assert solve('12 20\n1 3 1000000000\n3 2 1000000000\n1 4 1000000000\n4 2 1000000000\n1 5 1000000000\n5 2 1000000000\n1 6 1000000000\n6 2 1000000000\n1 7 1000000000\n7 2 1000000000\n1 8 1000000000\n8 2 1000000000\n1 9 1000000000\n9 2 1000000000\n1 10 1000000000\n10 2 1000000000\n1 11 1000000000\n11 2 1000000000\n1 12 1000000000\n12 2 1000000000\n') == '1\n1 2 10000000000\n'
    assert solve('50 0\n') == '0\n'
    assert solve('5 5\n1 2 3\n2 3 3\n3 4 3\n4 5 3\n5 1 3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
