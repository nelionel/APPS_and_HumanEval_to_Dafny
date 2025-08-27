import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n') == '4\n'
    assert solve('8 2\n') == '5\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 2\n') == '1\n'
    assert solve('8 8\n') == '0\n'
    assert solve('50 50\n') == '0\n'
    assert solve('344 344\n') == '0\n'
    assert solve('282475250 282475250\n') == '0\n'
    assert solve('8 282475250\n') == '0\n'
    assert solve('1000000000 1000000000\n') == '0\n'
    assert solve('16808 7\n') == '720\n'
    assert solve('2402 50\n') == '0\n'
    assert solve('343 2401\n') == '5040\n'
    assert solve('1582 301\n') == '2874\n'
    assert solve('421414245 4768815\n') == '0\n'
    assert solve('2401 343\n') == '5040\n'
    assert solve('2 1\n') == '1\n'
    assert solve('282475250 8\n') == '0\n'
    assert solve('8 7\n') == '35\n'
    assert solve('50 7\n') == '120\n'
    print('OK')

if __name__ == '__main__':
    main()
