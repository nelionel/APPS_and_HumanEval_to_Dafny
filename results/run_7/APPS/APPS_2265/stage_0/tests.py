import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('01100010\n00110\n') == '3\n'
    assert solve('1010111110\n0110\n') == '4\n'
    assert solve('1011101100\n1100001\n') == '3\n'
    assert solve('10010110100000101100\n11101\n') == '6\n'
    assert solve('0\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
