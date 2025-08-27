import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0\n') == '0\n'
    assert solve('1 0\n') == '0\n'
    assert solve('0 1\n') == '2\n'
    assert solve('-1 -1\n') == '3\n'
    assert solve('10 10\n') == '37\n'
    assert solve('0 6\n') == '22\n'
    assert solve('-7 -13\n') == '52\n'
    assert solve('37 -100\n') == '400\n'
    assert solve('99 100\n') == '398\n'
    assert solve('16 -32\n') == '128\n'
    assert solve('1 1\n') == '1\n'
    assert solve('-1 1\n') == '2\n'
    assert solve('-1 0\n') == '3\n'
    assert solve('3 -5\n') == '20\n'
    assert solve('0 -1\n') == '4\n'
    assert solve('1 -1\n') == '4\n'
    assert solve('100 100\n') == '397\n'
    assert solve('0 99\n') == '394\n'
    assert solve('-98 98\n') == '390\n'
    assert solve('-97 0\n') == '387\n'
    print('OK')

if __name__ == '__main__':
    main()
