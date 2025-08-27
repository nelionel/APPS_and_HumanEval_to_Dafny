import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n3 4 1 2\n') == '2.666666666666667\n'
    assert solve('5 1\n3 10 9 10 6\n') == '10.000000000000000\n'
    assert solve('5 2\n7 3 3 1 8\n') == '5.000000000000000\n'
    assert solve('5 3\n1 7 6 9 1\n') == '7.333333333333333\n'
    assert solve('5 4\n5 1 10 6 1\n') == '5.500000000000000\n'
    assert solve('5 5\n4 6 6 6 2\n') == '4.800000000000000\n'
    assert solve('3 2\n2 1 2\n') == '1.666666666666667\n'
    assert solve('1 1\n5000\n') == '5000.000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
