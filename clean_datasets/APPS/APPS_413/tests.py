import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6\n') == '2\n'
    assert solve('10 1\n') == '9\n'
    assert solve('1 2\n') == '1\n'
    assert solve('2 1\n') == '1\n'
    assert solve('1 3\n') == '3\n'
    assert solve('3 1\n') == '2\n'
    assert solve('2 10\n') == '5\n'
    assert solve('100 99\n') == '1\n'
    assert solve('99 100\n') == '50\n'
    assert solve('10 17\n') == '3\n'
    assert solve('666 6666\n') == '255\n'
    assert solve('6666 666\n') == '6000\n'
    assert solve('1 8192\n') == '13\n'
    assert solve('1 8193\n') == '27\n'
    assert solve('9999 10000\n') == '5000\n'
    assert solve('10000 9999\n') == '1\n'
    assert solve('10000 1\n') == '9999\n'
    assert solve('1234 5678\n') == '528\n'
    assert solve('9102 9103\n') == '4552\n'
    assert solve('8192 1\n') == '8191\n'
    print('OK')

if __name__ == '__main__':
    main()
