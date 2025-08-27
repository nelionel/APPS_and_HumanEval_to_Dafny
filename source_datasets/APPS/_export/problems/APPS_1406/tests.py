import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 2\n') == '1 1 2 \n1 2 1 \n'
    assert solve('3 2 1\n') == '-1\n'
    assert solve('7 2 3\n') == '1 1 1 1 2 2 2 \n1 1 2 2 1 1 2 \n1 2 1 2 1 2 1 \n'
    assert solve('9 2 3\n') == '-1\n'
    assert solve('2 1 1000\n') == '-1\n'
    assert solve('1000 2 8\n') == '-1\n'
    assert solve('513 2 9\n') == '-1\n'
    assert solve('82 3 4\n') == '-1\n'
    assert solve('244 3 5\n') == '-1\n'
    assert solve('1000 999 1\n') == '-1\n'
    assert solve('1 1 1\n') == '1 \n'
    assert solve('1 1 2\n') == '1 \n1 \n'
    assert solve('2 1 1\n') == '-1\n'
    assert solve('1 2 1\n') == '1 \n'
    assert solve('5 3 2\n') == '1 1 1 2 2 \n1 2 3 1 2 \n'
    assert solve('1 1000000000 1\n') == '1 \n'
    assert solve('27 3 3\n') == '1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3 \n1 1 1 2 2 2 3 3 3 1 1 1 2 2 2 3 3 3 1 1 1 2 2 2 3 3 3 \n1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 \n'
    assert solve('1 1 10\n') == '1 \n1 \n1 \n1 \n1 \n1 \n1 \n1 \n1 \n1 \n'
    print('OK')

if __name__ == '__main__':
    main()
