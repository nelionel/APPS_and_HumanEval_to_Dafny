import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 3\n') == '20 15\n'
    assert solve('8 2 4\n') == '35 32\n'
    assert solve('10 1 500\n') == '27 5000\n'
    assert solve('20 500 1\n') == '19019 20\n'
    assert solve('100 123 99\n') == '24453 9900\n'
    assert solve('500 1 1\n') == '1497 500\n'
    assert solve('500 500 500\n') == '499499 250000\n'
    assert solve('500 237 474\n') == '237025 237000\n'
    assert solve('1 2 3\n') == '0 3\n'
    assert solve('1 2 133\n') == '0 133\n'
    assert solve('1 2 100\n') == '0 100\n'
    assert solve('1 3 4\n') == '0 4\n'
    assert solve('1 10 15\n') == '0 15\n'
    assert solve('1 1 1\n') == '0 1\n'
    assert solve('1 2 5\n') == '0 5\n'
    assert solve('1 500 500\n') == '0 500\n'
    assert solve('1 3 8\n') == '0 8\n'
    assert solve('10 10 10\n') == '189 100\n'
    assert solve('1 3 5\n') == '0 5\n'
    assert solve('1 2 1\n') == '0 1\n'
    print('OK')

if __name__ == '__main__':
    main()
