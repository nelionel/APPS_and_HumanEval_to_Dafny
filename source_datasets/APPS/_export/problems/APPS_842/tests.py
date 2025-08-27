import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '11\n'
    assert solve('10\n') == '1001\n'
    assert solve('11\n') == '1111\n'
    assert solve('12\n') == '1221\n'
    assert solve('100\n') == '100001\n'
    assert solve('1321\n') == '13211231\n'
    assert solve('2\n') == '22\n'
    assert solve('3\n') == '33\n'
    assert solve('4\n') == '44\n'
    assert solve('5\n') == '55\n'
    assert solve('6\n') == '66\n'
    assert solve('7\n') == '77\n'
    assert solve('8\n') == '88\n'
    assert solve('9\n') == '99\n'
    assert solve('13\n') == '1331\n'
    assert solve('14\n') == '1441\n'
    assert solve('15\n') == '1551\n'
    assert solve('16\n') == '1661\n'
    assert solve('17\n') == '1771\n'
    assert solve('18\n') == '1881\n'
    print('OK')

if __name__ == '__main__':
    main()
