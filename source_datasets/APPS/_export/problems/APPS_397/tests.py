import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '0'
    assert solve('9 11\n') == '4'
    assert solve('5 0\n') == '3'
    assert solve('3 2\n') == '1'
    assert solve('4 1\n') == '2'
    assert solve('7 7\n') == '3'
    assert solve('9 26\n') == '2'
    assert solve('11 16\n') == '5'
    assert solve('19 35\n') == '10'
    assert solve('102 4175\n') == '11'
    assert solve('999999994 108004280\n') == '999952921'
    assert solve('99 3728\n') == '13'
    assert solve('100 3727\n') == '14'
    assert solve('103 1976\n') == '40'
    assert solve('104 2380\n') == '35'
    assert solve('105 1910\n') == '43'
    assert solve('106 634\n') == '69'
    assert solve('107 3295\n') == '26'
    assert solve('1001 102283\n') == '548'
    assert solve('1002 104108\n') == '545'
    print('OK')

if __name__ == '__main__':
    main()
