import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n') == '1111'
    assert solve('5 3\n') == '01010'
    assert solve('7 3\n') == '0010010'
    assert solve('1 1\n') == '1'
    assert solve('100 80\n') == '0000000000100000000001000000000010000000000100000000001000000000010000000000100000000001000000000010'
    assert solve('2 2\n') == '11'
    assert solve('3 3\n') == '111'
    assert solve('3 1\n') == '010'
    assert solve('4 2\n') == '0101'
    assert solve('5 5\n') == '11111'
    assert solve('5 1\n') == '00100'
    assert solve('6 6\n') == '111111'
    assert solve('6 4\n') == '010101'
    assert solve('6 2\n') == '001001'
    assert solve('30 22\n') == '000010000100001000010000100001'
    assert solve('79 61\n') == '0000000001000000000100000000010000000001000000000100000000010000000001000000000'
    assert solve('87 43\n') == '000000000000000000000010000000000000000000000100000000000000000000001000000000000000000'
    assert solve('81 1\n') == '000000000000000000000000000000000000000010000000000000000000000000000000000000000'
    assert solve('101 3\n') == '00000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000010'
    assert solve('11 3\n') == '00001000010'
    print('OK')

if __name__ == '__main__':
    main()
