import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 10\n') == '0.145833333333\n'
    assert solve('100000 5\n') == '0.999973749998\n'
    assert solve('3904 16384\n') == '0.081316166237\n'
    assert solve('97392 33\n') == '0.999781007423\n'
    assert solve('1 1\n') == '1.000000000000\n'
    assert solve('10000 100000\n') == '0.036463721466\n'
    assert solve('1 100000\n') == '0.000007629395\n'
    print('OK')

if __name__ == '__main__':
    main()
