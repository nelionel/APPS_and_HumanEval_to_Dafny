import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '2\n'
    assert solve('27\n') == '3\n'
    assert solve('3\n') == '1\n'
    assert solve('5\n') == '1\n'
    assert solve('10\n') == '2\n'
    assert solve('2000000000\n') == '2\n'
    assert solve('26\n') == '2\n'
    assert solve('7\n') == '1\n'
    assert solve('2\n') == '1\n'
    assert solve('11\n') == '1\n'
    assert solve('1000000007\n') == '1\n'
    assert solve('1000000009\n') == '1\n'
    assert solve('1999999999\n') == '3\n'
    assert solve('1000000011\n') == '2\n'
    assert solve('101\n') == '1\n'
    assert solve('103\n') == '1\n'
    assert solve('1001\n') == '3\n'
    assert solve('1003\n') == '3\n'
    assert solve('10001\n') == '3\n'
    assert solve('10003\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
