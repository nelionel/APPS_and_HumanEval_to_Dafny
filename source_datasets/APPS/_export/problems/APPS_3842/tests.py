import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 20 20\n6 2\n1 3\n2 6\n') == '5.000000000000000\n'
    assert solve('4 1 1\n2 3\n3 2\n2 3\n3 2\n') == '0.400000000000000\n'
    assert solve('3 12 12\n5 1\n2 2\n1 5\n') == '4.000000000000000\n'
    assert solve('3 12 12\n5 1\n4 4\n1 5\n') == '3.000000000000000\n'
    assert solve('3 1 1\n1 1\n1 1\n1 1\n') == '1.000000000000000\n'
    assert solve('1 4 6\n2 3\n') == '2.000000000000000\n'
    assert solve('1 3 4\n2 3\n') == '1.500000000000000\n'
    assert solve('2 1 1000000\n2 4\n5 2\n') == '250000.000000000000000\n'
    assert solve('2 1000000 1\n2 4\n5 2\n') == '200000.000000000000000\n'
    assert solve('2 1000000 1000000\n2 4\n5 2\n') == '312500.000000000000000\n'
    assert solve('6 2 2\n2 4\n5 2\n5 2\n2 4\n2 4\n5 2\n') == '0.625000000000000\n'
    assert solve('1 3 5\n2 3\n') == '1.666666666666667\n'
    assert solve('2 10 3\n2 4\n5 2\n') == '2.000000000000000\n'
    assert solve('2 10 4\n2 4\n5 2\n') == '2.000000000000000\n'
    assert solve('2 10 5\n2 4\n5 2\n') == '2.187500000000000\n'
    assert solve('2 5 8\n2 4\n5 2\n') == '2.125000000000000\n'
    assert solve('2 4 8\n2 4\n5 2\n') == '2.000000000000000\n'
    assert solve('2 3 8\n2 4\n5 2\n') == '2.000000000000000\n'
    assert solve('2 4 1\n2 4\n5 2\n') == '0.800000000000000\n'
    assert solve('2 4 2\n2 4\n5 2\n') == '0.875000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
