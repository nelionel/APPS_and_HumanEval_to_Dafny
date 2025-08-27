import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 75 25 100\n') == '50\n'
    assert solve('0 33 66 99\n') == '0\n'
    assert solve('10 90 20 80\n') == '60\n'
    assert solve('77 88 34 96\n') == '11\n'
    assert solve('26 83 13 27\n') == '1\n'
    assert solve('0 100 0 100\n') == '100\n'
    assert solve('0 14 0 28\n') == '14\n'
    assert solve('56 100 33 100\n') == '44\n'
    assert solve('0 100 99 100\n') == '1\n'
    assert solve('0 1 0 100\n') == '1\n'
    assert solve('0 50 50 100\n') == '0\n'
    assert solve('99 100 0 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
