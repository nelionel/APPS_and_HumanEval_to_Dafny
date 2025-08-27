import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 5 -1\n') == '12\n8\n10\n'
    assert solve('5\n1 1 1 2 0\n') == '4\n4\n4\n2\n4\n'
    assert solve('6\n-679 -2409 -3258 3095 -3291 -4462\n') == '21630\n21630\n19932\n8924\n21630\n19288\n'
    print('OK')

if __name__ == '__main__':
    main()
