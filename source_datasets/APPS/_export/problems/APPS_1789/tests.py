import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 1 5\n') == '1\n'
    assert solve('1 2 100 1\n') == '101\n'
    assert solve('1 100 1 100\n') == '199\n'
    assert solve('18 18 40 79\n') == '40\n'
    assert solve('18 18 40 81\n') == '40\n'
    assert solve('1 100 100 100\n') == '10000\n'
    assert solve('1 100 33 65\n') == '6468\n'
    assert solve('1 100 33 67\n') == '6567\n'
    assert solve('1 100 50 100\n') == '9950\n'
    assert solve('1 100 99 99\n') == '9900\n'
    assert solve('77 7 25 49\n') == '3406\n'
    assert solve('77 7 25 51\n') == '3475\n'
    print('OK')

if __name__ == '__main__':
    main()
