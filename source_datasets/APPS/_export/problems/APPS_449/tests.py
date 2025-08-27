import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('125\n') == '3\n'
    assert solve('43\n') == '5\n'
    assert solve('1000000000\n') == '10000000\n'
    assert solve('4\n') == '4\n'
    assert solve('5\n') == '1\n'
    assert solve('1\n') == '1\n'
    assert solve('74\n') == '8\n'
    assert solve('31\n') == '3\n'
    assert solve('59\n') == '8\n'
    assert solve('79\n') == '9\n'
    assert solve('7\n') == '3\n'
    assert solve('55\n') == '4\n'
    assert solve('40\n') == '2\n'
    assert solve('719\n') == '13\n'
    assert solve('847\n') == '13\n'
    assert solve('225\n') == '4\n'
    assert solve('4704\n') == '51\n'
    assert solve('1132\n') == '15\n'
    assert solve('7811\n') == '80\n'
    assert solve('7981\n') == '84\n'
    print('OK')

if __name__ == '__main__':
    main()
