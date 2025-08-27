import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '3\n4\n'
    assert solve('25\n') == '20\n'
    assert solve('2\n') == '-1\n'
    assert solve('1\n') == '2\n'
    assert solve('15\n') == '10\n16\n'
    assert solve('314\n') == '-1\n'
    assert solve('524800\n') == '1025\n'
    assert solve('5149487579894806\n') == '-1\n'
    assert solve('249999998807430810\n') == '1414213558\n'
    assert solve('1000000000000000000\n') == '-1\n'
    assert solve('4\n') == '-1\n'
    assert solve('5\n') == '-1\n'
    assert solve('6\n') == '6\n'
    assert solve('7\n') == '8\n'
    assert solve('8\n') == '-1\n'
    assert solve('9\n') == '-1\n'
    assert solve('10\n') == '5\n'
    assert solve('11\n') == '-1\n'
    assert solve('12\n') == '12\n'
    assert solve('13\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
