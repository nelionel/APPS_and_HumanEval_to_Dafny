import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 -2\n') == '0 2\n'
    assert solve('3 1\n') == '2 1\n'
    assert solve('-39 -69\n') == '-54 15\n'
    assert solve('-98 4\n') == '-47 -51\n'
    assert solve('-23 71\n') == '24 -47\n'
    assert solve('62 -28\n') == '17 45\n'
    assert solve('17 -95\n') == '-39 56\n'
    assert solve('64 10\n') == '37 27\n'
    assert solve('-100 -100\n') == '-100 0\n'
    assert solve('100 100\n') == '100 0\n'
    assert solve('100 -100\n') == '0 100\n'
    assert solve('-100 100\n') == '0 -100\n'
    print('OK')

if __name__ == '__main__':
    main()
