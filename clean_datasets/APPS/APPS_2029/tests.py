import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2\n1 3\n1 4\n') == '2.000000000000000000'
    assert solve('6 1\n2 1\n2 3\n2 5\n5 4\n5 6\n') == '0.500000000000000000'
    assert solve('5 5\n1 2\n2 3\n3 4\n3 5\n') == '3.333333333333333333'
    assert solve('3 1000000000\n3 2\n2 1\n') == '1000000000.000000000000000000'
    assert solve('2 1000000000\n2 1\n') == '1000000000.000000000000000000'
    assert solve('2 1\n2 1\n') == '1.000000000000000000'
    assert solve('4 1\n1 3\n1 4\n2 1\n') == '0.666666666666666667'
    assert solve('4 1\n4 1\n2 4\n3 1\n') == '1.000000000000000000'
    print('OK')

if __name__ == '__main__':
    main()
