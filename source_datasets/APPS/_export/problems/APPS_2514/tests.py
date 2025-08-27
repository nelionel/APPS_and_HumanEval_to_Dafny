import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 3 4\n3\n1 2\n3 4\n2 4\n') == '11\n12\n16\n'
    assert solve('4\n1 1 1 1\n3\n1 2\n2 1\n3 5\n') == '8\n4\n4\n'
    assert solve('2\n1 2\n3\n1 100\n2 100\n100 1000\n') == '102\n200\n2000\n'
    print('OK')

if __name__ == '__main__':
    main()
