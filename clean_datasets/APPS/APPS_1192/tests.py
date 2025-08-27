import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n1 2 3\n') == '0.833333333333333\n'
    assert solve('3 4\n1 3 2\n') == '1.458333333333334\n'
    assert solve('6 1\n4 2 5 1 3 6\n') == '6.380952380952381\n'
    assert solve('6 2\n1 4 6 5 2 3\n') == '6.954648526077097\n'
    assert solve('4 4\n2 3 1 4\n') == '2.818400000000000\n'
    assert solve('4 1\n3 4 2 1\n') == '4.100000000000000\n'
    assert solve('4 3\n3 1 2 4\n') == '2.824000000000000\n'
    assert solve('4 4\n4 2 3 1\n') == '3.285600000000000\n'
    assert solve('4 1\n1 2 4 3\n') == '1.900000000000000\n'
    assert solve('5 4\n4 3 2 5 1\n') == '5.435950617283950\n'
    assert solve('5 2\n3 1 2 5 4\n') == '4.342222222222222\n'
    assert solve('5 1\n3 5 1 2 4\n') == '5.066666666666666\n'
    assert solve('6 1\n5 2 3 4 1 6\n') == '7.285714285714286\n'
    assert solve('5 2\n4 3 2 1 5\n') == '4.862222222222222\n'
    assert solve('6 1\n5 3 4 6 2 1\n') == '10.142857142857142\n'
    assert solve('6 4\n1 2 3 4 5 6\n') == '6.280675233056186\n'
    assert solve('6 4\n6 5 4 3 2 1\n') == '8.719324766943814\n'
    assert solve('1 1\n1\n') == '0.000000000000000\n'
    assert solve('1 4\n1\n') == '0.000000000000000\n'
    assert solve('2 4\n1 2\n') == '0.493827160493827\n'
    print('OK')

if __name__ == '__main__':
    main()
