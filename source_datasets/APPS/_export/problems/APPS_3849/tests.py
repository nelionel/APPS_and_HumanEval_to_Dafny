import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n0101\n') == 'quailty\n'
    assert solve('6 1\n010101\n') == 'once again\n'
    assert solve('6 5\n010101\n') == 'tokitsukaze\n'
    assert solve('4 1\n0011\n') == 'once again\n'
    assert solve('1 1\n1\n') == 'tokitsukaze\n'
    assert solve('1 1\n0\n') == 'tokitsukaze\n'
    assert solve('2 1\n11\n') == 'tokitsukaze\n'
    assert solve('2 1\n00\n') == 'tokitsukaze\n'
    assert solve('2 2\n01\n') == 'tokitsukaze\n'
    assert solve('2 1\n10\n') == 'tokitsukaze\n'
    assert solve('20 17\n01001001101010111011\n') == 'once again\n'
    assert solve('10 10\n0111010011\n') == 'tokitsukaze\n'
    assert solve('10 5\n0001000000\n') == 'tokitsukaze\n'
    assert solve('10 2\n0000011000\n') == 'tokitsukaze\n'
    assert solve('10 1\n0111111111\n') == 'tokitsukaze\n'
    assert solve('10 1\n1111011111\n') == 'tokitsukaze\n'
    assert solve('10 1\n1111111111\n') == 'tokitsukaze\n'
    assert solve('5 3\n10110\n') == 'quailty\n'
    assert solve('10 6\n0001110111\n') == 'quailty\n'
    assert solve('10 7\n0011111011\n') == 'quailty\n'
    print('OK')

if __name__ == '__main__':
    main()
