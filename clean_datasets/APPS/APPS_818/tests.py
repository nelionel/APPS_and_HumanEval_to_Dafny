import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '-1\n'
    assert solve('5\n') == '10080'
    assert solve('6\n') == '100170'
    assert solve('4\n') == '1050'
    assert solve('15\n') == '100000000000110'
    assert solve('16\n') == '1000000000000050'
    assert solve('17\n') == '10000000000000080'
    assert solve('7\n') == '1000020'
    assert solve('120\n') == '100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000170'
    assert solve('8\n') == '10000200'
    assert solve('3\n') == '210\n'
    assert solve('2\n') == '-1\n'
    assert solve('9\n') == '100000110'
    assert solve('10\n') == '1000000050'
    assert solve('11\n') == '10000000080'
    assert solve('12\n') == '100000000170'
    assert solve('13\n') == '1000000000020'
    assert solve('14\n') == '10000000000200'
    assert solve('121\n') == '1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000020'
    assert solve('122\n') == '10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000200'
    print('OK')

if __name__ == '__main__':
    main()
