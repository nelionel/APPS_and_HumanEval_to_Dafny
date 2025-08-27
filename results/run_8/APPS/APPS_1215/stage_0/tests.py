import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '4'
    assert solve('1\n') == '0'
    assert solve('17\n') == '0'
    assert solve('36\n') == '262144'
    assert solve('47\n') == '0'
    assert solve('60\n') == '1073741824'
    assert solve('56\n') == '268435456'
    assert solve('27\n') == '0'
    assert solve('11\n') == '0'
    assert solve('12\n') == '64'
    assert solve('39\n') == '0'
    assert solve('59\n') == '0'
    assert solve('2\n') == '2'
    assert solve('8\n') == '16'
    assert solve('5\n') == '0'
    assert solve('7\n') == '0'
    assert solve('44\n') == '4194304'
    assert solve('57\n') == '0'
    assert solve('3\n') == '0'
    assert solve('19\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
