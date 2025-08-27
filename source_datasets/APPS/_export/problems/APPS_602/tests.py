import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == 'Adams\n'
    assert solve('8\n') == 'Van Buren\n'
    assert solve('29\n') == 'Harding\n'
    assert solve('1\n') == 'Washington\n'
    assert solve('3\n') == 'Jefferson\n'
    assert solve('4\n') == 'Madison\n'
    assert solve('5\n') == 'Monroe\n'
    assert solve('6\n') == 'Adams\n'
    assert solve('7\n') == 'Jackson\n'
    assert solve('9\n') == 'Harrison\n'
    assert solve('10\n') == 'Tyler\n'
    assert solve('11\n') == 'Polk\n'
    assert solve('12\n') == 'Taylor\n'
    assert solve('13\n') == 'Fillmore\n'
    assert solve('14\n') == 'Pierce\n'
    assert solve('15\n') == 'Buchanan\n'
    assert solve('16\n') == 'Lincoln\n'
    assert solve('17\n') == 'Johnson\n'
    assert solve('18\n') == 'Grant\n'
    assert solve('19\n') == 'Hayes\n'
    print('OK')

if __name__ == '__main__':
    main()
