import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1\n1 1\n500 4\n217871987498122 10\n100000000000000001 1\n') == '8\n0\n500\n2128012501878\n899999999999999999\n'
    assert solve('1\n1000000000000000000 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
