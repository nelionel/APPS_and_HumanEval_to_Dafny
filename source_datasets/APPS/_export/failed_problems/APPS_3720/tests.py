import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == 'Vasya\n'
    assert solve('2\n') == 'Petya\n'
    assert solve('8\n') == 'Petya\n'
    assert solve('52\n') == 'Petya\n'
    assert solve('53\n') == 'Vasya\n'
    assert solve('3\n') == 'Vasya\n'
    assert solve('4\n') == 'Vasya\n'
    assert solve('5\n') == 'Vasya\n'
    assert solve('6\n') == 'Vasya\n'
    assert solve('7\n') == 'Vasya\n'
    assert solve('9\n') == 'Vasya\n'
    assert solve('10\n') == 'Vasya\n'
    assert solve('11\n') == 'Vasya\n'
    assert solve('12\n') == 'Vasya\n'
    assert solve('13\n') == 'Vasya\n'
    assert solve('14\n') == 'Vasya\n'
    assert solve('15\n') == 'Vasya\n'
    assert solve('16\n') == 'Vasya\n'
    assert solve('17\n') == 'Vasya\n'
    assert solve('18\n') == 'Vasya\n'
    print('OK')

if __name__ == '__main__':
    main()
