import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\npergament\npermanent\n') == '1\n4 6\n'
    assert solve('6\nwookie\ncookie\n') == '1\n-1 -1\n'
    assert solve('4\npetr\negor\n') == '2\n1 2\n'
    assert solve('6\ndouble\nbundle\n') == '2\n4 1\n'
    assert solve('1\na\na\n') == '0\n-1 -1\n'
    assert solve('1\na\nb\n') == '1\n-1 -1\n'
    assert solve('2\naa\naa\n') == '0\n-1 -1\n'
    assert solve('2\nzz\nzz\n') == '0\n-1 -1\n'
    assert solve('2\nzx\nzz\n') == '1\n-1 -1\n'
    assert solve('2\nzz\nzx\n') == '1\n-1 -1\n'
    assert solve('2\nxy\nzz\n') == '2\n-1 -1\n'
    assert solve('2\nzz\nxy\n') == '2\n-1 -1\n'
    assert solve('2\nzx\nxz\n') == '0\n2 1\n'
    assert solve('2\nab\nbc\n') == '1\n1 2\n'
    assert solve('2\nab\ncb\n') == '1\n-1 -1\n'
    assert solve('2\nxx\nyy\n') == '2\n-1 -1\n'
    assert solve('10\ncdcddbacdb\naababacabc\n') == '8\n7 8\n'
    assert solve('2\nab\ncd\n') == '2\n-1 -1\n'
    assert solve('2\naa\nab\n') == '1\n-1 -1\n'
    assert solve('3\nabc\nbca\n') == '2\n1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
