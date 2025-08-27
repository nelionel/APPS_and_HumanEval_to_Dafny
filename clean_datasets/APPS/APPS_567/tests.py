import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 3 9\n') == '8\n'
    assert solve('2\n2 999995\n') == '5\n'
    assert solve('1\n20\n') == '19\n'
    assert solve('6\n2 3 500000 999997 999998 999999\n') == '499999\n'
    assert solve('1\n999999\n') == '1\n'
    assert solve('1\n510000\n') == '490000\n'
    assert solve('3\n2 5 27\n') == '26\n'
    assert solve('2\n600000 800000\n') == '400000\n'
    assert solve('5\n2 5 6 27 29\n') == '28\n'
    assert solve('1\n500001\n') == '499999\n'
    assert solve('10\n3934 38497 42729 45023 51842 68393 77476 82414 91465 98055\n') == '98054\n'
    assert solve('1\n900000\n') == '100000\n'
    assert solve('1\n500000\n') == '499999\n'
    assert solve('1\n999998\n') == '2\n'
    assert solve('3\n999997 999998 999999\n') == '3\n'
    assert solve('2\n999997 999999\n') == '3\n'
    assert solve('2\n2 999998\n') == '2\n'
    assert solve('2\n500000 500001\n') == '499999\n'
    assert solve('1\n500002\n') == '499998\n'
    assert solve('1\n700000\n') == '300000\n'
    print('OK')

if __name__ == '__main__':
    main()
