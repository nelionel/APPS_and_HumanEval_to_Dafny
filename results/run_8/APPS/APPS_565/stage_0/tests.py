import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 13 9\n') == '24'
    assert solve('13 3 6\n') == '9'
    assert solve('3 8 20\n') == '12'
    assert solve('1 2 3\n') == '6'
    assert solve('100 100 100\n') == '297'
    assert solve('9 5 5\n') == '12'
    assert solve('88 89 7\n') == '18'
    assert solve('50 80 70\n') == '153'
    assert solve('80 81 82\n') == '243'
    assert solve('100 98 99\n') == '294'
    assert solve('65 69 67\n') == '198'
    assert solve('55 56 76\n') == '168'
    assert solve('78 3 79\n') == '9'
    assert solve('4 49 50\n') == '15'
    assert solve('80 90 80\n') == '237'
    assert solve('40 50 50\n') == '123'
    assert solve('70 70 80\n') == '210'
    assert solve('50 20 50\n') == '60'
    assert solve('90 56 56\n') == '165'
    assert solve('66 66 37\n') == '108'
    print('OK')

if __name__ == '__main__':
    main()
