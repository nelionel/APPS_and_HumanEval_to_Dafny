import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '4'
    assert solve('10\n') == '21'
    assert solve('2\n') == '1'
    assert solve('1000000000000\n') == '20140978692096'
    assert solve('999999999999\n') == '20140978692095'
    assert solve('23131234\n') == '293058929'
    assert solve('100000\n') == '877968'
    assert solve('1024\n') == '5120'
    assert solve('536870912\n') == '7784628224'
    assert solve('536870911\n') == '7784628223'
    assert solve('536870913\n') == '8321499136'
    assert solve('123456789\n') == '1680249144'
    assert solve('200\n') == '844'
    assert solve('3\n') == '3'
    assert solve('5\n') == '8'
    assert solve('6\n') == '9'
    assert solve('7\n') == '11'
    assert solve('1000\n') == '5052'
    assert solve('12000\n') == '84624'
    assert solve('65536\n') == '524288'
    print('OK')

if __name__ == '__main__':
    main()
