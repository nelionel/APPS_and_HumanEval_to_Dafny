import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '5\n'
    assert solve('10 1\n') == '55\n'
    assert solve('723 9\n') == '157557417\n'
    assert solve('1000 10\n') == '414070642\n'
    assert solve('1000 1\n') == '500500\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 10\n') == '1\n'
    assert solve('1000 2\n') == '917124963\n'
    assert solve('1 2\n') == '1\n'
    assert solve('678 7\n') == '778650919\n'
    assert solve('398 8\n') == '725195161\n'
    assert solve('526 2\n') == '226076855\n'
    print('OK')

if __name__ == '__main__':
    main()
