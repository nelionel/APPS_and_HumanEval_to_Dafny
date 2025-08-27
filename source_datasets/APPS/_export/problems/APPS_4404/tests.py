import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2019/04/30\n') == 'Heisei\n'
    assert solve('2019/11/01\n') == 'TBD\n'
    assert solve('2019/01/01\n') == 'Heisei\n'
    assert solve('2019/02/28\n') == 'Heisei\n'
    assert solve('2019/04/29\n') == 'Heisei\n'
    assert solve('2019/05/01\n') == 'TBD\n'
    assert solve('2019/10/10\n') == 'TBD\n'
    assert solve('2019/12/31\n') == 'TBD\n'
    print('OK')

if __name__ == '__main__':
    main()
