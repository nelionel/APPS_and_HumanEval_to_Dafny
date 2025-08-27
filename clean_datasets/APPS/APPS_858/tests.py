import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '0\n'
    assert solve('3\n') == '1\n'
    assert solve('2\n') == '0\n'
    assert solve('4\n') == '0\n'
    assert solve('5\n') == '2\n'
    assert solve('6\n') == '1\n'
    assert solve('7\n') == '3\n'
    assert solve('8\n') == '0\n'
    assert solve('9\n') == '4\n'
    assert solve('10\n') == '1\n'
    assert solve('11\n') == '5\n'
    assert solve('12\n') == '2\n'
    assert solve('13\n') == '6\n'
    assert solve('14\n') == '3\n'
    assert solve('15\n') == '7\n'
    assert solve('16\n') == '0\n'
    assert solve('17\n') == '8\n'
    assert solve('18\n') == '1\n'
    assert solve('19\n') == '9\n'
    assert solve('20\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
