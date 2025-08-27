import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2\n2\n100\n') == '2\n'
    assert solve('5\n1\n0\n150\n') == '0\n'
    assert solve('30\n40\n50\n6000\n') == '213\n'
    print('OK')

if __name__ == '__main__':
    main()
