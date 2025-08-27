import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 2\n') == '1\n'
    assert solve('1 3 1\n') == '2\n'
    assert solve('2 3 3\n') == '1\n'
    assert solve('2 3 1\n') == '5\n'
    assert solve('7 1 1\n') == '1\n'
    assert solve('15 8 5\n') == '437760187\n'
    assert solve('100 8 8\n') == '467571711\n'
    assert solve('100 8 3\n') == '938282570\n'
    assert solve('100 8 1\n') == '755868507\n'
    assert solve('77 7 7\n') == '237739357\n'
    assert solve('98 7 6\n') == '736412603\n'
    assert solve('57 5 1\n') == '151419294\n'
    assert solve('33 4 2\n') == '938946695\n'
    assert solve('86 7 4\n') == '505044568\n'
    assert solve('91 4 3\n') == '908754076\n'
    assert solve('92 8 6\n') == '127339651\n'
    print('OK')

if __name__ == '__main__':
    main()
