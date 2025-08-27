import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n2 0 1\n') == '4\n2 3 2\n'
    assert solve('3 1\n0 0 0\n') == '1\n0 1 0\n'
    assert solve('4 6\n2 4 3 5\n') == '0\n2 4 3 5\n'
    assert solve('5 1\n0 0 0 0 1\n') == '2\n0 1 0 1 1\n'
    assert solve('10 500\n164 44 238 205 373 249 87 30 239 90\n') == '903\n164 336 238 262 373 249 251 249 251 249\n'
    assert solve('1 1\n1\n') == '0\n1\n'
    assert solve('5 1\n0 0 0 0 0\n') == '2\n0 1 0 1 0\n'
    assert solve('5 1\n0 0 0 0 1\n') == '2\n0 1 0 1 1\n'
    assert solve('5 2\n0 0 0 1 0\n') == '3\n0 2 0 2 0\n'
    assert solve('5 5\n1 4 0 0 0\n') == '6\n1 4 1 4 1\n'
    assert solve('5 10\n1 2 1 0 1\n') == '16\n1 9 1 9 1\n'
    assert solve('5 10\n0 1 0 1 0\n') == '18\n0 10 0 10 0\n'
    assert solve('10 5\n0 2 3 0 0 1 0 2 3 1\n') == '13\n0 5 3 2 3 2 3 2 3 2\n'
    assert solve('10 1\n0 0 0 0 0 0 0 0 1 0\n') == '4\n0 1 0 1 0 1 0 1 1 0\n'
    assert solve('10 436\n13 16 45 9 10 17 5 26 10 12\n') == '2017\n13 423 45 391 45 391 45 391 45 391\n'
    assert solve('10 438\n71 160 43 326 128 35 41 247 30 49\n') == '1060\n71 367 71 367 128 310 128 310 128 310\n'
    assert solve('10 431\n121 24 93 59 243 147 1 254 75 168\n') == '1036\n121 310 121 310 243 188 243 254 177 254\n'
    assert solve('10 10\n0 0 0 0 0 0 0 0 0 0\n') == '50\n0 10 0 10 0 10 0 10 0 10\n'
    assert solve('10 10\n0 0 1 0 0 0 1 0 0 0\n') == '48\n0 10 1 9 1 9 1 9 1 9\n'
    assert solve('10 10\n0 0 0 1 0 0 1 0 0 0\n') == '48\n0 10 0 10 0 10 1 9 1 9\n'
    print('OK')

if __name__ == '__main__':
    main()
