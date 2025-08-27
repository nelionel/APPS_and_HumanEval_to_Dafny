import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '4 5'
    assert solve('6\n') == '8 10'
    assert solve('1\n') == '-1'
    assert solve('17\n') == '144 145'
    assert solve('67\n') == '2244 2245'
    assert solve('10\n') == '24 26'
    assert solve('14\n') == '48 50'
    assert solve('22\n') == '120 122'
    assert solve('23\n') == '264 265'
    assert solve('246\n') == '15128 15130'
    assert solve('902\n') == '203400 203402'
    assert solve('1000000000\n') == '1250000000 750000000'
    assert solve('1998\n') == '998000 998002'
    assert solve('2222222\n') == '1234567654320 1234567654322'
    assert solve('2222226\n') == '1234572098768 1234572098770'
    assert solve('1111110\n') == '308641358024 308641358026'
    assert solve('9999998\n') == '24999990000000 24999990000002'
    assert solve('1024\n') == '1280 768'
    assert solve('8388608\n') == '10485760 6291456'
    assert solve('4\n') == '5 3'
    print('OK')

if __name__ == '__main__':
    main()
