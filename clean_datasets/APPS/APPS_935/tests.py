import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == 'Malvika\n'
    assert solve('2 3\n') == 'Malvika\n'
    assert solve('3 3\n') == 'Akshat\n'
    assert solve('20 68\n') == 'Malvika\n'
    assert solve('1 1\n') == 'Akshat\n'
    assert solve('1 2\n') == 'Akshat\n'
    assert solve('1 3\n') == 'Akshat\n'
    assert solve('2 1\n') == 'Akshat\n'
    assert solve('2 2\n') == 'Malvika\n'
    assert solve('3 1\n') == 'Akshat\n'
    assert solve('3 2\n') == 'Malvika\n'
    assert solve('68 42\n') == 'Malvika\n'
    assert solve('1 35\n') == 'Akshat\n'
    assert solve('25 70\n') == 'Akshat\n'
    assert solve('59 79\n') == 'Akshat\n'
    assert solve('65 63\n') == 'Akshat\n'
    assert solve('46 6\n') == 'Malvika\n'
    assert solve('28 82\n') == 'Malvika\n'
    assert solve('98 98\n') == 'Malvika\n'
    assert solve('98 99\n') == 'Malvika\n'
    print('OK')

if __name__ == '__main__':
    main()
