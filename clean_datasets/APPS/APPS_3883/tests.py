import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '1.000000000000\n'
    assert solve('1 3\n') == '-1\n'
    assert solve('4 1\n') == '1.250000000000\n'
    assert solve('1000000000 1000000000\n') == '1000000000.000000000000\n'
    assert solve('1000000000 1\n') == '1.000000001000\n'
    assert solve('991691248 43166756\n') == '47039000.181818180000\n'
    assert solve('973970808 679365826\n') == '826668317.000000000000\n'
    assert solve('404878182 80324806\n') == '80867164.666666672000\n'
    assert solve('405262931 391908625\n') == '398585778.000000000000\n'
    assert solve('758323881 37209930\n') == '39776690.549999997000\n'
    assert solve('405647680 36668977\n') == '36859721.416666664000\n'
    assert solve('750322953 61458580\n') == '67648461.083333328000\n'
    assert solve('406032429 31993512\n') == '36502161.750000000000\n'
    assert solve('1000000000 111111111\n') == '111111111.099999990000\n'
    assert solve('999999999 111111111\n') == '111111111.000000000000\n'
    assert solve('999999998 111111111\n') == '138888888.625000000000\n'
    assert solve('888888888 111111111\n') == '124999999.875000000000\n'
    assert solve('1 1000000000\n') == '-1\n'
    assert solve('999899988 13\n') == '13.000000117012\n'
    assert solve('481485937 21902154\n') == '22881276.863636363000\n'
    print('OK')

if __name__ == '__main__':
    main()
