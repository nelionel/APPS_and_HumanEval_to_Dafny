import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '1 1\n'
    assert solve('2 3\n') == '2 0\n'
    assert solve('7 3\n') == '3 2\n'
    assert solve('100 100\n') == '100 0\n'
    assert solve('4 10\n') == '4 3\n'
    assert solve('6 10\n') == '6 2\n'
    assert solve('6 11\n') == '6 2\n'
    assert solve('10 40\n') == '10 15\n'
    assert solve('11 56\n') == '11 22\n'
    assert solve('34 30\n') == '30 2\n'
    assert solve('33 33\n') == '33 0\n'
    assert solve('100 45\n') == '45 27\n'
    assert solve('100 23\n') == '23 38\n'
    assert solve('45 12\n') == '12 16\n'
    assert solve('1 1\n') == '1 0\n'
    assert solve('1 100\n') == '1 49\n'
    assert solve('100 1\n') == '1 49\n'
    assert solve('68 59\n') == '59 4\n'
    assert solve('45 99\n') == '45 27\n'
    assert solve('99 100\n') == '99 0\n'
    print('OK')

if __name__ == '__main__':
    main()
