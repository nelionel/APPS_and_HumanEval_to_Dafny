import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '1\n'
    assert solve('3\n') == '0\n'
    assert solve('2\n') == '1\n'
    assert solve('5\n') == '1\n'
    assert solve('7\n') == '0\n'
    assert solve('8\n') == '0\n'
    assert solve('9\n') == '1\n'
    assert solve('1\n') == '1\n'
    assert solve('21\n') == '1\n'
    assert solve('14\n') == '0\n'
    assert solve('360561\n') == '0\n'
    assert solve('25\n') == '0\n'
    assert solve('85\n') == '1\n'
    assert solve('699049\n') == '1\n'
    assert solve('699047\n') == '0\n'
    assert solve('6\n') == '0\n'
    assert solve('10\n') == '1\n'
    assert solve('699050\n') == '1\n'
    assert solve('699048\n') == '0\n'
    assert solve('1000000\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
