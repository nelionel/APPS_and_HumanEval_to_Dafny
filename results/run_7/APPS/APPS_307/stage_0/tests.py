import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 3 4\n') == '800\n'
    assert solve('1 1 1 1\n') == '256\n'
    assert solve('10 2 1 5\n') == '320\n'
    assert solve('4 2 7 2\n') == '576\n'
    assert solve('489 292 127 263\n') == '41856\n'
    assert solve('9557 5242 1190 7734\n') == '472384\n'
    assert solve('1480320 1969946 1158387 3940412\n') == '306848928\n'
    assert solve('0 0 0 0\n') == '0\n'
    assert solve('5000000 5000000 5000000 5000000\n') == '1280000000\n'
    assert solve('1048576 256 1048576 1048576\n') == '268435456\n'
    assert solve('2073144 2073145 0 0\n') == '66340608\n'
    assert solve('1000000 0 0 1\n') == '0\n'
    assert solve('2 1 1 1\n') == '288\n'
    assert solve('0 5000000 5000000 5000000\n') == '0\n'
    assert solve('4494839 1140434 3336818 4921605\n') == '890719296\n'
    assert solve('2363223 3835613 926184 3190201\n') == '283088352\n'
    assert solve('198044 2268164 2811743 1458798\n') == '50699264\n'
    assert solve('5 5 1 0\n') == '160\n'
    assert solve('1 1 1 4\n') == '256\n'
    assert solve('3 3 4 4\n') == '768\n'
    print('OK')

if __name__ == '__main__':
    main()
