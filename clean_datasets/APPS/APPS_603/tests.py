import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 6 9\n') == '6\n'
    assert solve('4 4 4\n') == '4\n'
    assert solve('0 0 0\n') == '0\n'
    assert solve('0 3 6\n') == '3\n'
    assert solve('7 8 9\n') == '7\n'
    assert solve('8 8 9\n') == '8\n'
    assert solve('15 3 999\n') == '339\n'
    assert solve('32 62 92\n') == '62\n'
    assert solve('123456789 123456789 123456789\n') == '123456789\n'
    assert solve('3 5 5\n') == '4\n'
    assert solve('666806767 385540591 357848286\n') == '470065214\n'
    assert solve('80010646 727118126 817880463\n') == '541669744\n'
    assert solve('829651016 732259171 572879931\n') == '711596705\n'
    assert solve('242854896 442432924 180395753\n') == '288561190\n'
    assert solve('139978911 5123031 935395222\n') == '360165721\n'
    assert solve('553182792 10264076 395427398\n') == '319624755\n'
    assert solve('597790453 720437830 855459575\n') == '724562619\n'
    assert solve('494914467 356982656 757942689\n') == '536613270\n'
    assert solve('908118348 67156409 217974865\n') == '397749873\n'
    assert solve('952726009 629846517 972974334\n') == '851848953\n'
    print('OK')

if __name__ == '__main__':
    main()
