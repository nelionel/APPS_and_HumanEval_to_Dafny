import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('19\n') == '1 8\n'
    assert solve('16\n') == 'NO\n'
    assert solve('1\n') == 'NO\n'
    assert solve('2\n') == 'NO\n'
    assert solve('3\n') == 'NO\n'
    assert solve('4\n') == 'NO\n'
    assert solve('5\n') == '1 1\n'
    assert solve('6\n') == 'NO\n'
    assert solve('7\n') == '1 2\n'
    assert solve('8\n') == 'NO\n'
    assert solve('9\n') == '1 3\n'
    assert solve('10\n') == 'NO\n'
    assert solve('11\n') == '1 4\n'
    assert solve('12\n') == 'NO\n'
    assert solve('13\n') == '1 5\n'
    assert solve('14\n') == 'NO\n'
    assert solve('15\n') == '1 6\n'
    assert solve('16\n') == 'NO\n'
    assert solve('17\n') == '1 7\n'
    assert solve('18\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
