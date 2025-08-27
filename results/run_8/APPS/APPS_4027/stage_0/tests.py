import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '0\n'
    assert solve('5\n') == '1\n'
    assert solve('6\n') == '1\n'
    assert solve('2000000000\n') == '0\n'
    assert solve('1999999999\n') == '0\n'
    assert solve('1999999997\n') == '1\n'
    assert solve('1999999998\n') == '1\n'
    assert solve('1\n') == '1\n'
    assert solve('69420\n') == '0\n'
    assert solve('999999998\n') == '1\n'
    assert solve('65535\n') == '0\n'
    assert solve('27397633\n') == '1\n'
    assert solve('46341\n') == '1\n'
    assert solve('1000271094\n') == '1\n'
    assert solve('84457\n') == '1\n'
    assert solve('2\n') == '1\n'
    assert solve('250489\n') == '1\n'
    assert solve('1777777\n') == '1\n'
    assert solve('1825468885\n') == '1\n'
    assert solve('4\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
