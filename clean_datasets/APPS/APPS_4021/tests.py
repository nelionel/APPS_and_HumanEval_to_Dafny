import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('4\n') == '2\n'
    assert solve('27\n') == '5\n'
    assert solve('42\n') == '6\n'
    assert solve('1\n') == '1\n'
    assert solve('3\n') == '1\n'
    assert solve('64\n') == '267\n'
    assert solve('5\n') == '1\n'
    assert solve('6\n') == '2\n'
    assert solve('7\n') == '1\n'
    assert solve('8\n') == '5\n'
    assert solve('9\n') == '2\n'
    assert solve('10\n') == '2\n'
    assert solve('11\n') == '1\n'
    assert solve('12\n') == '5\n'
    assert solve('13\n') == '1\n'
    assert solve('14\n') == '2\n'
    assert solve('15\n') == '1\n'
    assert solve('16\n') == '14\n'
    assert solve('17\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
