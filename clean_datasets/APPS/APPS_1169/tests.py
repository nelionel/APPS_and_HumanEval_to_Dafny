import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '0 1\n'
    assert solve('3 1\n') == '1 1\n'
    assert solve('20 55\n') == '0 9\n'
    assert solve('20 54\n') == '0 9\n'
    assert solve('20 56\n') == '0 8\n'
    assert solve('100000 3950493829\n') == '0 11111\n'
    assert solve('100000 49997\n') == '6 99683\n'
    assert solve('100 0\n') == '100 100\n'
    assert solve('1 0\n') == '1 1\n'
    assert solve('15 4\n') == '7 11\n'
    assert solve('100000 4999950000\n') == '0 0\n'
    assert solve('18889 138011083\n') == '0 2274\n'
    assert solve('100 100\n') == '0 85\n'
    assert solve('5 5\n') == '0 1\n'
    assert solve('4 6\n') == '0 0\n'
    assert solve('2 1\n') == '0 0\n'
    assert solve('5 10\n') == '0 0\n'
    assert solve('10 2\n') == '6 7\n'
    assert solve('3 2\n') == '0 0\n'
    assert solve('6 15\n') == '0 0\n'
    print('OK')

if __name__ == '__main__':
    main()
