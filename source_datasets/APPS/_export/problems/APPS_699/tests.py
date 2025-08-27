import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 1 10\n') == '-1\n'
    assert solve('10 6 40\n') == '2 8 14 20 26 \n'
    assert solve('10 1 20\n') == '1 2 3 4 5 6 7 8 9 10 \n'
    assert solve('84817 1 33457\n') == '-1\n'
    assert solve('21 37 99\n') == '16 53 \n'
    assert solve('78 7 15\n') == '-1\n'
    assert solve('74 17 27\n') == '-1\n'
    assert solve('79 23 43\n') == '-1\n'
    assert solve('32 33 3\n') == '-1\n'
    assert solve('55 49 44\n') == '-1\n'
    assert solve('64 59 404\n') == '54 113 172 231 290 \n'
    assert solve('61 69 820\n') == '8 77 146 215 284 353 422 491 560 629 698 \n'
    assert solve('17 28 532\n') == '11 39 67 95 123 151 179 207 235 263 291 319 347 375 403 431 459 487 515 \n'
    assert solve('46592 52 232\n') == '-1\n'
    assert solve('1541 58 648\n') == '-1\n'
    assert solve('15946 76 360\n') == '-1\n'
    assert solve('30351 86 424\n') == '-1\n'
    assert solve('500000000 1000000000 1000000000\n') == '500000000 \n'
    assert solve('1 1000000000 1000000000\n') == '999999999 \n'
    assert solve('10 6 11\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
