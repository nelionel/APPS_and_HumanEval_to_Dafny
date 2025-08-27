import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 3\n') == '1'
    assert solve('3\n1 1 2\n') == '4'
    assert solve('6\n1 4 5 2 3 3\n') == '2928'
    assert solve('8\n8 7 5 4 6 6 6 6\n') == '351360'
    assert solve('8\n1 2 3 9 100 100 100 100\n') == '109296'
    assert solve('1\n364489807\n') == '0'
    assert solve('1\n194945396\n') == '0'
    assert solve('9\n25401015 88843847 702650194 306965770 57623156 571088345 835502151 56113403 116176210\n') == '168126961'
    assert solve('3\n855856619 518546431 920370158\n') == '604662698'
    assert solve('7\n686312223 948248999 138090108 566544521 711825575 414057105 925454439\n') == '75238511'
    assert solve('5\n516767827 377951584 355810087 196333905 38926793\n') == '733758401'
    assert solve('9\n347223417 807654168 573530036 826123287 366028010 257025851 15406743 784063803 132844347\n') == '932879531'
    assert solve('7\n177679021 237356752 791250000 455912656 693129227 678510224 60382864\n') == '14393405'
    assert solve('7\n8134640 667059306 8969950 85702040 20230430 99994612 105359016\n') == '264207095'
    assert solve('1\n911130621\n') == '0'
    assert solve('4\n1 1 8 10\n') == '108'
    print('OK')

if __name__ == '__main__':
    main()
