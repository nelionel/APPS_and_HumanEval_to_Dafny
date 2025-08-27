import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == 'Ehab'
    assert solve('2\n') == 'Mahmoud'
    assert solve('10000\n') == 'Mahmoud'
    assert solve('33333\n') == 'Ehab'
    assert solve('5\n') == 'Ehab'
    assert solve('1000000000\n') == 'Mahmoud'
    assert solve('999999999\n') == 'Ehab'
    assert solve('123123123\n') == 'Ehab'
    assert solve('22222221\n') == 'Ehab'
    assert solve('22222220\n') == 'Mahmoud'
    assert solve('3\n') == 'Ehab'
    assert solve('4\n') == 'Mahmoud'
    assert solve('6\n') == 'Mahmoud'
    assert solve('7\n') == 'Ehab'
    assert solve('8\n') == 'Mahmoud'
    assert solve('9\n') == 'Ehab'
    assert solve('10\n') == 'Mahmoud'
    assert solve('536870912\n') == 'Mahmoud'
    assert solve('536870913\n') == 'Ehab'
    assert solve('536870911\n') == 'Ehab'
    print('OK')

if __name__ == '__main__':
    main()
