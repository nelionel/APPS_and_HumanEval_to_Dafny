import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('19 00\n255 1 100 1\n') == '25200.0000\n'
    assert solve('17 41\n1000 6 15 11\n') == '1365.0000\n'
    assert solve('16 34\n61066 14 50 59\n') == '43360.0000\n'
    assert solve('18 18\n23331 86 87 41\n') == '49590.0000\n'
    assert solve('10 48\n68438 8 18 29\n') == '36187.2000\n'
    assert solve('08 05\n63677 9 83 25\n') == '186252.0000\n'
    assert solve('00 00\n100000 100 100 100\n') == '100000.0000\n'
    assert solve('20 55\n100000 100 100 100\n') == '80000.0000\n'
    assert solve('23 59\n100000 100 100 100\n') == '80000.0000\n'
    assert solve('00 00\n1 100 100 100\n') == '100.0000\n'
    assert solve('21 26\n33193 54 97 66\n') == '39032.8000\n'
    assert solve('20 45\n33756 24 21 1\n') == '567100.8000\n'
    assert solve('14 33\n92062 59 89 72\n') == '110146.4000\n'
    assert solve('01 24\n92730 5 35 29\n') == '94920.0000\n'
    assert solve('20 58\n93398 43 86 99\n') == '64947.2000\n'
    assert solve('23 04\n37170 81 32 64\n') == '14873.6000\n'
    assert solve('01 38\n70542 27 74 26\n') == '200836.0000\n'
    assert solve('04 28\n38505 65 25 95\n') == '10150.0000\n'
    assert solve('00 10\n33077 21 40 22\n') == '60160.0000\n'
    assert solve('10 44\n66449 67 90 83\n') == '72090.0000\n'
    print('OK')

if __name__ == '__main__':
    main()
