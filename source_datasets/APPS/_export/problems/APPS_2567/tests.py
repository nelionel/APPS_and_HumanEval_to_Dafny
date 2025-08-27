import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1\n1\n3\n00000\n4\n1110000\n2\n101\n') == '1\n000\n0000\n11\n'
    assert solve('1\n7\n0000000000001\n') == '0000000\n'
    print('OK')

if __name__ == '__main__':
    main()
