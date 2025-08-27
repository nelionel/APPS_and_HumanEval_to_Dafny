import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 4\n') == '3\n'
    assert solve('1 10000\n') == '1\n'
    assert solve('10000 1\n') == '10000\n'
    assert solve('99 10\n') == '10\n'
    assert solve('100 10\n') == '10\n'
    assert solve('101 10\n') == '11\n'
    assert solve('10000 10000\n') == '1\n'
    assert solve('1 1\n') == '1\n'
    assert solve('8772 81\n') == '109\n'
    assert solve('3447 629\n') == '6\n'
    assert solve('3497 7202\n') == '1\n'
    assert solve('3982 4784\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
