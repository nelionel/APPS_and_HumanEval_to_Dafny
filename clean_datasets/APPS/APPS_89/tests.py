import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '4\n'
    assert solve('4\n') == '6\n'
    assert solve('21\n') == '121\n'
    assert solve('100\n') == '2550\n'
    assert solve('1\n') == '1\n'
    assert solve('5\n') == '9\n'
    assert solve('6\n') == '12\n'
    assert solve('7\n') == '16\n'
    assert solve('8\n') == '20\n'
    assert solve('9\n') == '25\n'
    assert solve('10\n') == '30\n'
    assert solve('11\n') == '36\n'
    assert solve('12\n') == '42\n'
    assert solve('13\n') == '49\n'
    assert solve('14\n') == '56\n'
    assert solve('15\n') == '64\n'
    assert solve('16\n') == '72\n'
    assert solve('17\n') == '81\n'
    assert solve('18\n') == '90\n'
    print('OK')

if __name__ == '__main__':
    main()
