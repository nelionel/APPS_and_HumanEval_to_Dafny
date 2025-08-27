import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1.1 3.4 2.5\n') == 'z^y^x\n'
    assert solve('2.0 2.0 2.0\n') == 'x^y^z\n'
    assert solve('1.9 1.8 1.7\n') == '(x^y)^z\n'
    assert solve('2.0 2.1 2.2\n') == 'x^z^y\n'
    assert solve('1.5 1.7 2.5\n') == '(z^x)^y\n'
    assert solve('1.1 1.1 1.1\n') == '(x^y)^z\n'
    assert solve('4.2 1.1 1.2\n') == '(x^y)^z\n'
    assert solve('113.9 125.2 88.8\n') == 'z^x^y\n'
    assert solve('185.9 9.6 163.4\n') == 'y^z^x\n'
    assert solve('198.7 23.7 89.1\n') == 'y^z^x\n'
    assert solve('141.1 108.1 14.9\n') == 'z^y^x\n'
    assert solve('153.9 122.1 89.5\n') == 'z^y^x\n'
    assert solve('25.9 77.0 144.8\n') == 'x^y^z\n'
    assert solve('38.7 142.2 89.8\n') == 'x^z^y\n'
    assert solve('51.5 156.3 145.1\n') == 'x^z^y\n'
    assert solve('193.9 40.7 19.7\n') == 'z^y^x\n'
    assert solve('51.8 51.8 7.1\n') == 'z^x^y\n'
    assert solve('64.6 117.1 81.6\n') == 'x^z^y\n'
    assert solve('7.0 131.1 7.4\n') == 'x^z^y\n'
    assert solve('149.4 15.5 82.0\n') == 'y^z^x\n'
    print('OK')

if __name__ == '__main__':
    main()
