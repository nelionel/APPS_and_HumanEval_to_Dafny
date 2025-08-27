import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '19\n'
    assert solve('2\n') == '28\n'
    assert solve('13\n') == '136\n'
    assert solve('101\n') == '1432\n'
    assert solve('1023\n') == '100270\n'
    assert solve('9999\n') == '10800010\n'
    assert solve('10000\n') == '10800100\n'
    assert solve('2333\n') == '310060\n'
    assert solve('9139\n') == '10134010\n'
    assert solve('9859\n') == '10422001\n'
    assert solve('5987\n') == '2221201\n'
    assert solve('3\n') == '37\n'
    assert solve('4\n') == '46\n'
    assert solve('5\n') == '55\n'
    assert solve('7\n') == '73\n'
    assert solve('9\n') == '91\n'
    assert solve('10\n') == '109\n'
    assert solve('15\n') == '154\n'
    assert solve('51\n') == '613\n'
    assert solve('99\n') == '1414\n'
    print('OK')

if __name__ == '__main__':
    main()
