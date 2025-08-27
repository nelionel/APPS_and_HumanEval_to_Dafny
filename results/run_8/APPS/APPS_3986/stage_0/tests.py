import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 4\n') == 'ababacd\n'
    assert solve('4 7\n') == '-1\n'
    assert solve('10 5\n') == 'abababacde\n'
    assert solve('47 2\n') == 'abababababababababababababababababababababababa\n'
    assert solve('10 7\n') == 'ababacdefg\n'
    assert solve('20 7\n') == 'abababababababacdefg\n'
    assert solve('26 26\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('47 1\n') == '-1\n'
    assert solve('128 26\n') == 'ababababababababababababababababababababababababababababababababababababababababababababababababababababcdefghijklmnopqrstuvwxyz\n'
    assert solve('4585 1\n') == '-1\n'
    assert solve('1000000 1\n') == '-1\n'
    assert solve('6795 1\n') == '-1\n'
    assert solve('12 17\n') == '-1\n'
    assert solve('1 1\n') == 'a\n'
    assert solve('2 2\n') == 'ab\n'
    assert solve('1 2\n') == '-1\n'
    assert solve('1 26\n') == '-1\n'
    assert solve('26 2\n') == 'ababababababababababababab\n'
    assert solve('123 21\n') == 'ababababababababababababababababababababababababababababababababababababababababababababababababababababcdefghijklmnopqrstu\n'
    assert solve('3 3\n') == 'abc\n'
    print('OK')

if __name__ == '__main__':
    main()
