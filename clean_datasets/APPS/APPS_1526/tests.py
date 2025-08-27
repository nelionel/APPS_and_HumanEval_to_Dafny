import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5 4\n') == '2\n'
    assert solve('2 6 3\n') == '5\n'
    assert solve('31 41 5\n') == '23\n'
    assert solve('50 50 50\n') == '0\n'
    assert solve('27 39 17\n') == '17\n'
    assert solve('19 43 41\n') == '13\n'
    assert solve('39 49 21\n') == '19\n'
    assert solve('50 50 49\n') == '2\n'
    assert solve('0 0 50\n') == '50\n'
    assert solve('0 50 50\n') == '25\n'
    assert solve('0 49 49\n') == '26\n'
    assert solve('0 0 0\n') == '0\n'
    assert solve('0 0 1\n') == '1\n'
    assert solve('26 37 19\n') == '16\n'
    assert solve('20 10 19\n') == '7\n'
    assert solve('13 48 20\n') == '33\n'
    print('OK')

if __name__ == '__main__':
    main()
