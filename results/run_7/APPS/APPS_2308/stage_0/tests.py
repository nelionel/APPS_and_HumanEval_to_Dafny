import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1010\n11\n10001\n110\n1\n1\n1010101010101\n11110000\n') == '1\n3\n0\n0\n'
    assert solve('1\n11\n10\n') == '0\n'
    assert solve('1\n1010101010111000110\n1\n') == '1\n'
    assert solve('1\n1010101010111000100110\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
