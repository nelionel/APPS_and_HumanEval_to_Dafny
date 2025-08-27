import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 2 2\n') == 'Polycarp\n'
    assert solve('4 7 7 4\n') == 'Vasiliy\n'
    assert solve('20 0 7 22\n') == 'Polycarp\n'
    assert solve('80 100 83 97\n') == 'Vasiliy\n'
    assert solve('80 100 77 103\n') == 'Vasiliy\n'
    assert solve('55000 60000 55003 60100\n') == 'Polycarp\n'
    assert solve('100000 100000 100000 99999\n') == 'Vasiliy\n'
    assert solve('100000 99999 100000 100000\n') == 'Polycarp\n'
    assert solve('0 100000 100000 99999\n') == 'Polycarp\n'
    assert solve('0 100000 99999 100000\n') == 'Polycarp\n'
    assert solve('0 90000 89999 89999\n') == 'Vasiliy\n'
    assert solve('0 1 0 2\n') == 'Polycarp\n'
    assert solve('0 1 1 0\n') == 'Polycarp\n'
    assert solve('0 1 1 1\n') == 'Polycarp\n'
    assert solve('0 1 1 2\n') == 'Polycarp\n'
    assert solve('0 1 2 0\n') == 'Polycarp\n'
    assert solve('0 1 2 1\n') == 'Polycarp\n'
    assert solve('0 1 2 2\n') == 'Polycarp\n'
    assert solve('0 2 0 1\n') == 'Vasiliy\n'
    assert solve('0 2 1 0\n') == 'Vasiliy\n'
    print('OK')

if __name__ == '__main__':
    main()
