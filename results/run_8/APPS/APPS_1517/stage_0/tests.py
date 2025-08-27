import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '18\n'
    assert solve('5\n') == '1800\n'
    assert solve('13\n') == '695720788\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '0\n'
    assert solve('4\n') == '0\n'
    assert solve('6\n') == '0\n'
    assert solve('15\n') == '150347555\n'
    assert solve('16\n') == '0\n'
    assert solve('7\n') == '670320\n'
    assert solve('8\n') == '0\n'
    assert solve('9\n') == '734832000\n'
    assert solve('10\n') == '0\n'
    assert solve('11\n') == '890786230\n'
    assert solve('12\n') == '0\n'
    assert solve('14\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
