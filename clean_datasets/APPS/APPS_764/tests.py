import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1010\n') == '3\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('2\n00\n') == '2\n'
    assert solve('2\n10\n') == '0\n'
    assert solve('2\n01\n') == '0\n'
    assert solve('2\n11\n') == '1\n'
    assert solve('3\n000\n') == '3\n'
    assert solve('3\n100\n') == '0\n'
    assert solve('3\n010\n') == '0\n'
    assert solve('3\n110\n') == '2\n'
    assert solve('3\n001\n') == '0\n'
    assert solve('3\n101\n') == '2\n'
    assert solve('3\n011\n') == '2\n'
    assert solve('3\n111\n') == '0\n'
    assert solve('4\n0000\n') == '4\n'
    assert solve('4\n1000\n') == '0\n'
    assert solve('4\n0100\n') == '0\n'
    assert solve('4\n1100\n') == '2\n'
    assert solve('4\n0010\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
