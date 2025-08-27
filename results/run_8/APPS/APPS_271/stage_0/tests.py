import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '0\n'
    assert solve('113\n') == '110\n'
    assert solve('1000000000\n') == '1000000000\n'
    assert solve('5432359\n') == '5432360\n'
    assert solve('999999994\n') == '999999990\n'
    assert solve('10\n') == '10\n'
    assert solve('9\n') == '10\n'
    assert solve('1\n') == '0\n'
    assert solve('0\n') == '0\n'
    assert solve('3\n') == '0\n'
    assert solve('4\n') == '0\n'
    assert solve('6\n') == '10\n'
    assert solve('7\n') == '10\n'
    assert solve('8\n') == '10\n'
    assert solve('19\n') == '20\n'
    assert solve('100\n') == '100\n'
    assert solve('997\n') == '1000\n'
    assert solve('9994\n') == '9990\n'
    assert solve('10002\n') == '10000\n'
    assert solve('100000\n') == '100000\n'
    print('OK')

if __name__ == '__main__':
    main()
