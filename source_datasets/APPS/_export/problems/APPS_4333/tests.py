import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0 0 1\n') == '-1 1 -1 0\n'
    assert solve('2 3 6 6\n') == '3 10 -1 7\n'
    assert solve('31 -41 -59 26\n') == '-126 -64 -36 -131\n'
    assert solve('0 1 1 0\n') == '2 1 1 2\n'
    assert solve('0 -100 -100 100\n') == '-300 0 -200 -200\n'
    assert solve('100 100 99 100\n') == '99 99 100 99\n'
    assert solve('100 100 100 99\n') == '101 99 101 100\n'
    assert solve('67 -89 -90 -11\n') == '-168 -168 -11 -246\n'
    assert solve('-100 100 100 -100\n') == '300 100 100 300\n'
    assert solve('99 77 55 -99\n') == '231 -143 275 33\n'
    assert solve('1 2 3 4\n') == '1 6 -1 4\n'
    print('OK')

if __name__ == '__main__':
    main()
