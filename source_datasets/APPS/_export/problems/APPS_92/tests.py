import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2\n') == '20\n'
    assert solve('5 6 7\n') == '1520\n'
    assert solve('91 42 25\n') == '3076687\n'
    assert solve('38 47 5\n') == '160665\n'
    assert solve('82 29 45\n') == '3504808\n'
    assert solve('40 15 33\n') == '460153\n'
    assert solve('35 5 21\n') == '55282\n'
    assert solve('71 2 1\n') == '811\n'
    assert solve('22 44 41\n') == '1063829\n'
    assert solve('73 19 29\n') == '1047494\n'
    assert solve('76 12 17\n') == '330197\n'
    assert solve('16 10 49\n') == '146199\n'
    assert solve('59 99 33\n') == '7052988\n'
    assert solve('17 34 25\n') == '306673\n'
    assert solve('21 16 9\n') == '45449\n'
    assert solve('31 51 29\n') == '1255099\n'
    assert solve('26 41 17\n') == '402568\n'
    assert solve('85 19 5\n') == '139747\n'
    assert solve('36 61 45\n') == '3253358\n'
    assert solve('76 58 25\n') == '3635209\n'
    print('OK')

if __name__ == '__main__':
    main()
