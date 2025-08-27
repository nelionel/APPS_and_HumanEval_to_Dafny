import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5\n7\n11\n1\n2000000000000\n') == '8\n11\n19\n1\n3999999999987\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('1\n576460752303423487\n') == '1152921504606846915\n'
    assert solve('3\n576460752303423484\n576460752303423484\n576460752303423485\n') == '1152921504606846911\n1152921504606846911\n1152921504606846912\n'
    print('OK')

if __name__ == '__main__':
    main()
