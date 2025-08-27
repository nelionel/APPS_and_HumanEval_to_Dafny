import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n30\n67\n4\n14\n') == '10 0 0\n20 0 1\n-1\n3 1 0\n'
    assert solve('2\n556\n556\n') == '183 0 1\n183 0 1\n'
    assert solve('1\n1\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
