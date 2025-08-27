import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 0 0\n0 0 0\n0 0 1\n') == '001\n010\n100\n'
    assert solve('1 0 1\n8 8 8\n2 0 3\n') == '010\n011\n100\n'
    assert solve('13 85 77\n25 50 45\n65 79 9\n') == '000\n010\n000\n'
    assert solve('96 95 5\n8 84 74\n67 31 61\n') == '011\n011\n101\n'
    assert solve('24 54 37\n60 63 6\n1 84 26\n') == '110\n101\n011\n'
    assert solve('23 10 40\n15 6 40\n92 80 77\n') == '101\n100\n000\n'
    assert solve('62 74 80\n95 74 93\n2 47 95\n') == '010\n001\n110\n'
    assert solve('80 83 48\n26 0 66\n47 76 37\n') == '000\n000\n010\n'
    assert solve('32 15 65\n7 54 36\n5 51 3\n') == '111\n101\n001\n'
    assert solve('22 97 12\n71 8 24\n100 21 64\n') == '100\n001\n100\n'
    assert solve('46 37 13\n87 0 50\n90 8 55\n') == '111\n011\n000\n'
    assert solve('57 43 58\n20 82 83\n66 16 52\n') == '111\n010\n110\n'
    assert solve('45 56 93\n47 51 59\n18 51 63\n') == '101\n011\n100\n'
    assert solve('47 66 67\n14 1 37\n27 81 69\n') == '001\n001\n110\n'
    assert solve('26 69 69\n85 18 23\n14 22 74\n') == '110\n001\n010\n'
    assert solve('10 70 65\n94 27 25\n74 66 30\n') == '111\n010\n100\n'
    assert solve('97 1 74\n15 99 1\n88 68 86\n') == '001\n011\n000\n'
    assert solve('36 48 42\n45 41 66\n26 64 1\n') == '001\n111\n010\n'
    assert solve('52 81 97\n29 77 71\n66 11 2\n') == '100\n100\n111\n'
    assert solve('18 66 33\n19 49 49\n48 46 26\n') == '011\n100\n000\n'
    print('OK')

if __name__ == '__main__':
    main()
