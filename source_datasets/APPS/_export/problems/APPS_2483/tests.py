import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 7 2\n7 8 1\n8 12 1\n') == '2\n'
    assert solve('3 4\n1 3 2\n3 4 4\n1 4 3\n') == '3\n'
    assert solve('9 4\n56 60 4\n33 37 2\n89 90 3\n32 43 1\n67 68 3\n49 51 3\n31 32 3\n70 71 1\n11 12 3\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
