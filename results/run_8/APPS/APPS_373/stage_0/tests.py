import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n') == '1\n'
    assert solve('1\n') == '1\n'
    assert solve('4\n') == '1\n'
    assert solve('3\n') == '1\n'
    assert solve('158260522\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('1000000000\n') == '1\n'
    assert solve('5\n') == '1\n'
    assert solve('7\n') == '1\n'
    assert solve('9\n') == '1\n'
    assert solve('10\n') == '1\n'
    assert solve('11\n') == '1\n'
    assert solve('12\n') == '1\n'
    assert solve('13\n') == '1\n'
    assert solve('641009859\n') == '1\n'
    assert solve('802593587\n') == '1\n'
    assert solve('819819\n') == '1\n'
    assert solve('524125987\n') == '1\n'
    assert solve('959461493\n') == '1\n'
    assert solve('33313246\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
