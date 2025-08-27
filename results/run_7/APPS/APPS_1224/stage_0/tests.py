import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('106\n') == '4 2\n'
    assert solve('1024\n') == '-1\n'
    assert solve('10460353208\n') == '21 1\n'
    assert solve('748307129767950488\n') == '37 25\n'
    assert solve('450283905890997368\n') == '37 1\n'
    assert solve('298023223876953128\n') == '1 25\n'
    assert solve('8\n') == '1 1\n'
    assert solve('258489532\n') == '15 12\n'
    assert solve('2541865828954\n') == '26 4\n'
    assert solve('19073486347808\n') == '9 19\n'
    assert solve('150094635296999246\n') == '36 3\n'
    assert solve('61457664964242466\n') == '32 24\n'
    assert solve('11920928955078134\n') == '2 23\n'
    assert solve('1\n') == '-1\n'
    assert solve('2\n') == '-1\n'
    assert solve('126\n') == '-1\n'
    assert solve('1000000000000000000\n') == '-1\n'
    assert solve('999999999999999999\n') == '-1\n'
    assert solve('748307129767950592\n') == '-1\n'
    assert solve('59604644775390625\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
