import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 9\n') == '2 2 L\n'
    assert solve('4 3 24\n') == '4 3 R\n'
    assert solve('2 4 4\n') == '1 2 R\n'
    assert solve('3 10 24\n') == '2 2 R\n'
    assert solve('10 3 59\n') == '10 3 L\n'
    assert solve('10000 10000 160845880\n') == '8043 2940 R\n'
    assert solve('1 1 1\n') == '1 1 L\n'
    assert solve('1 1 2\n') == '1 1 R\n'
    assert solve('1 10000 1\n') == '1 1 L\n'
    assert solve('1 10000 20000\n') == '1 10000 R\n'
    assert solve('10000 1 1\n') == '1 1 L\n'
    assert solve('10000 1 10000\n') == '5000 1 R\n'
    assert solve('10000 1 20000\n') == '10000 1 R\n'
    assert solve('3 2 1\n') == '1 1 L\n'
    assert solve('3 2 2\n') == '1 1 R\n'
    assert solve('3 2 3\n') == '1 2 L\n'
    assert solve('3 2 4\n') == '1 2 R\n'
    assert solve('3 2 5\n') == '2 1 L\n'
    assert solve('3 2 6\n') == '2 1 R\n'
    assert solve('3 2 7\n') == '2 2 L\n'
    print('OK')

if __name__ == '__main__':
    main()
