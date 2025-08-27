import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4 2\n') == '3\n'
    assert solve('6 13 1\n') == '4\n'
    assert solve('1 4 3\n') == '-1\n'
    assert solve('5 8 2\n') == '4\n'
    assert solve('8 10 3\n') == '-1\n'
    assert solve('1 5 2\n') == '3\n'
    assert solve('6 8 3\n') == '-1\n'
    assert solve('21 29 2\n') == '9\n'
    assert solve('17 27 3\n') == '11\n'
    assert solve('1 1000000 10000\n') == '137970\n'
    assert solve('690059 708971 10000\n') == '-1\n'
    assert solve('12357 534133 2\n') == '138\n'
    assert solve('838069 936843 3\n') == '142\n'
    assert solve('339554 696485 4\n') == '168\n'
    assert solve('225912 522197 5\n') == '190\n'
    assert solve('404430 864261 6\n') == '236\n'
    assert solve('689973 807140 7\n') == '236\n'
    assert solve('177146 548389 8\n') == '240\n'
    assert solve('579857 857749 9\n') == '300\n'
    assert solve('35648 527231 10\n') == '280\n'
    print('OK')

if __name__ == '__main__':
    main()
