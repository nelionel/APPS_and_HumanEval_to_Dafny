import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n0\n') == '3'
    assert solve('4\n1010\n') == '2'
    assert solve('20\n10101010101010\n') == '962'
    assert solve('2\n11\n') == '1'
    assert solve('5\n00101\n') == '5'
    assert solve('10\n100101\n') == '155'
    assert solve('4\n0011\n') == '4'
    assert solve('7\n1100\n') == '56'
    assert solve('8\n01010001\n') == '8'
    assert solve('6\n10\n') == '62'
    assert solve('17\n011100101100110\n') == '68'
    assert solve('22\n1110011010100111\n') == '1408'
    assert solve('17\n1110110111010101\n') == '34'
    assert solve('11\n10100000100\n') == '11'
    assert solve('20\n10100001011\n') == '10230'
    assert solve('16\n101011\n') == '15248'
    assert solve('33\n0001100010001100110000\n') == '67584'
    assert solve('30\n111001000100\n') == '7857600'
    assert solve('40\n1001\n') == '1029761794578'
    assert solve('31\n101\n') == '2110188507'
    print('OK')

if __name__ == '__main__':
    main()
