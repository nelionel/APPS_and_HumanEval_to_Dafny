import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 3 4\n1 10 100\n10000000000000000 10000000000000000 10000000000000000\n23 34 45\n') == '4\n55\n15000000000000000\n51\n'
    assert solve('1\n111 2 3\n') == '58\n'
    print('OK')

if __name__ == '__main__':
    main()
