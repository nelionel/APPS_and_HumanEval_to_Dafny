import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2\n') == '3\n'
    assert solve('3 3 3\n') == '1\n'
    assert solve('4 3 2\n') == '6\n'
    assert solve('4 5 2\n') == '7\n'
    assert solve('28 6 3\n') == '110682188\n'
    assert solve('5 100 1\n') == '16\n'
    assert solve('50 6 3\n') == '295630102\n'
    assert solve('10 13 6\n') == '48\n'
    assert solve('20 16 14\n') == '236\n'
    assert solve('1 10 1\n') == '1\n'
    assert solve('8 11 4\n') == '47\n'
    assert solve('16 5 4\n') == '16175\n'
    assert solve('5 26 17\n') == '0\n'
    assert solve('35 47 42\n') == '0\n'
    assert solve('11 6 2\n') == '975\n'
    assert solve('54 60 16\n') == '931055544\n'
    assert solve('47 5 1\n') == '164058640\n'
    assert solve('70 6 1\n') == '592826579\n'
    assert solve('40 77 77\n') == '0\n'
    assert solve('96 9 6\n') == '362487247\n'
    print('OK')

if __name__ == '__main__':
    main()
