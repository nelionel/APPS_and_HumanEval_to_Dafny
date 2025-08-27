import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 7 4\n') == '2\n'
    assert solve('11 10 9\n') == '9\n'
    assert solve('1000000 1000000000000 1000000000000\n') == '999999\n'
    assert solve('1000000 948240928204 329810943092\n') == '347813\n'
    assert solve('1 1 1\n') == '0\n'
    assert solve('133333 329230329032 493028310923\n') == '133332\n'
    assert solve('39209 9404 9402\n') == '39200\n'
    assert solve('39209 9404 9403\n') == '39204\n'
    assert solve('39209 9404 9404\n') == '39204\n'
    assert solve('998999 1 998998998323\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
