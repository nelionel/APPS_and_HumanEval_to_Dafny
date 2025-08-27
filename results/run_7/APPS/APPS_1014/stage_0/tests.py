import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == 'white\n1 2\n'
    assert solve('3\n') == 'black\n'
    assert solve('4\n') == 'white\n1 2\n'
    assert solve('6\n') == 'white\n1 2\n'
    assert solve('10\n') == 'white\n1 2\n'
    assert solve('16\n') == 'white\n1 2\n'
    assert solve('100\n') == 'white\n1 2\n'
    assert solve('10006\n') == 'white\n1 2\n'
    assert solve('99966246\n') == 'white\n1 2\n'
    assert solve('1000000000\n') == 'white\n1 2\n'
    assert solve('999999999\n') == 'black\n'
    assert solve('999999997\n') == 'black\n'
    assert solve('900001\n') == 'black\n'
    assert solve('775681\n') == 'black\n'
    assert solve('666666\n') == 'white\n1 2\n'
    assert solve('12345\n') == 'black\n'
    assert solve('111111\n') == 'black\n'
    assert solve('346367\n') == 'black\n'
    assert solve('13\n') == 'black\n'
    assert solve('11\n') == 'black\n'
    print('OK')

if __name__ == '__main__':
    main()
