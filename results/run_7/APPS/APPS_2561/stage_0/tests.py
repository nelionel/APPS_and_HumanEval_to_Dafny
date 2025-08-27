import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0\n2\n1073741823\n') == '1\n2\n1073741824\n'
    assert solve('9\n2\n2\n8\n228\n1\n4\n8\n8\n1488\n') == '2\n2\n2\n16\n2\n2\n2\n2\n32\n'
    print('OK')

if __name__ == '__main__':
    main()
