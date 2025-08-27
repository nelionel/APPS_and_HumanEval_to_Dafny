import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1f\n') == '1\n'
    assert solve('2d\n') == '10\n'
    assert solve('4a\n') == '11\n'
    assert solve('5e\n') == '18\n'
    assert solve('2c\n') == '13\n'
    assert solve('1b\n') == '5\n'
    assert solve('1000000000000000000d\n') == '3999999999999999994\n'
    assert solve('999999999999999997a\n') == '3999999999999999988\n'
    assert solve('1c\n') == '6\n'
    assert solve('1d\n') == '3\n'
    assert solve('1e\n') == '2\n'
    assert solve('1a\n') == '4\n'
    assert solve('2a\n') == '11\n'
    assert solve('2b\n') == '12\n'
    assert solve('2e\n') == '9\n'
    assert solve('2f\n') == '8\n'
    assert solve('3a\n') == '4\n'
    assert solve('3b\n') == '5\n'
    assert solve('3c\n') == '6\n'
    assert solve('3d\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
