import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n') == '11\n'
    assert solve('1 2\n') == '3\n'
    assert solve('4 6\n') == '10\n'
    assert solve('1000000 1000\n') == '1250800\n'
    assert solve('999983 1000\n') == '999983001\n'
    assert solve('2 2\n') == '5\n'
    assert solve('5 5\n') == '26\n'
    assert solve('100 2\n') == '201\n'
    assert solve('101 10\n') == '1011\n'
    assert solve('1 1000\n') == '1001\n'
    assert solve('2 997\n') == '999\n'
    assert solve('1000000 2\n') == '2000001\n'
    assert solve('524288 2\n') == '1048577\n'
    assert solve('720720 1000\n') == '728990\n'
    assert solve('810000 901\n') == '811800\n'
    assert solve('123456 789\n') == '152131\n'
    assert solve('666666 666\n') == '813732\n'
    assert solve('808201 900\n') == '809999\n'
    assert solve('996004 999\n') == '998000\n'
    assert solve('994009 997\n') == '991026974\n'
    print('OK')

if __name__ == '__main__':
    main()
