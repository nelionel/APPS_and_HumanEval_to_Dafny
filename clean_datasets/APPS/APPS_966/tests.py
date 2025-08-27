import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1987\n') == '2013\n'
    assert solve('2013\n') == '2014\n'
    assert solve('1000\n') == '1023\n'
    assert solve('1001\n') == '1023\n'
    assert solve('1234\n') == '1235\n'
    assert solve('5555\n') == '5601\n'
    assert solve('9000\n') == '9012\n'
    assert solve('1111\n') == '1203\n'
    assert solve('8999\n') == '9012\n'
    assert solve('4572\n') == '4573\n'
    assert solve('6666\n') == '6701\n'
    assert solve('2001\n') == '2013\n'
    assert solve('3000\n') == '3012\n'
    assert solve('7712\n') == '7801\n'
    assert solve('8088\n') == '8091\n'
    assert solve('1594\n') == '1596\n'
    assert solve('6016\n') == '6017\n'
    assert solve('8800\n') == '8901\n'
    assert solve('3331\n') == '3401\n'
    assert solve('5090\n') == '5091\n'
    print('OK')

if __name__ == '__main__':
    main()
