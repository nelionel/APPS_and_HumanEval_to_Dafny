import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('(()((\n') == '1\n2\n1 3 \n'
    assert solve(')(\n') == '0\n'
    assert solve('(()())\n') == '1\n4\n1 2 5 6 \n'
    assert solve('()\n') == '1\n2\n1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
