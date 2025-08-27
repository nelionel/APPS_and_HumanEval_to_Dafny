import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1\n2\n3\n12\n12345\n15116544\n387420489\n') == '0\n-1\n2\n-1\n-1\n12\n36\n'
    assert solve('1\n999838675\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
