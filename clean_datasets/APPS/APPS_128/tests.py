import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '10\n'
    assert solve('1 10\n') == '0\n'
    assert solve('100000 2\n') == '399990\n'
    assert solve('1 1\n') == '0\n'
    assert solve('8 3\n') == '27\n'
    assert solve('7 1\n') == '11\n'
    assert solve('100000 40000\n') == '4799960000\n'
    assert solve('1 1000\n') == '0\n'
    assert solve('100 45\n') == '4905\n'
    assert solve('9 2\n') == '26\n'
    assert solve('456 78\n') == '58890\n'
    assert solve('100000 50000\n') == '4999950000\n'
    assert solve('100000 50001\n') == '4999950000\n'
    assert solve('100000 50002\n') == '4999950000\n'
    assert solve('100000 50003\n') == '4999950000\n'
    assert solve('100000 49998\n') == '4999949994\n'
    assert solve('100000 49997\n') == '4999949985\n'
    assert solve('99999 49998\n') == '4999849998\n'
    assert solve('99999 49997\n') == '4999849991\n'
    assert solve('99999 49996\n') == '4999849980\n'
    print('OK')

if __name__ == '__main__':
    main()
