import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 1000\n011\n') == '2\n'
    assert solve('4 4 100500\n0110\n1010\n0101\n1001\n') == '1\n'
    assert solve('2 0 1000\n') == '1\n'
    assert solve('2 1 1000\n11\n') == '1\n'
    assert solve('5 0 13\n') == '12\n'
    assert solve('5 3 19\n10001\n10001\n00110\n') == '2\n'
    assert solve('3 0 100500\n') == '6\n'
    assert solve('4 0 100500\n') == '90\n'
    assert solve('5 0 100500\n') == '2040\n'
    assert solve('6 0 100500\n') == '67950\n'
    assert solve('3 1 100501\n101\n') == '2\n'
    assert solve('4 2 100501\n1010\n1010\n') == '1\n'
    assert solve('5 2 100501\n10010\n10100\n') == '15\n'
    assert solve('6 4 100501\n100010\n100100\n010100\n000011\n') == '2\n'
    assert solve('7 4 100501\n0100010\n0000101\n0100100\n0000011\n') == '6\n'
    assert solve('8 1 110101\n01000100\n') == '91470\n'
    assert solve('8 2 110101\n01000100\n01000100\n') == '67950\n'
    assert solve('8 2 910911\n01000100\n01010000\n') == '148140\n'
    assert solve('8 2 910911\n01000100\n00101000\n') == '323460\n'
    assert solve('500 0 99990001\n') == '93391035\n'
    print('OK')

if __name__ == '__main__':
    main()
