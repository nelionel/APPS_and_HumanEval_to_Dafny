import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n15 2 3\n5 10\n7 5 2\n10 12\n1 100 100\n100 100\n') == '40\n34\n0\n'
    assert solve('7\n1 1 1\n1 1\n100 100 100\n100 100\n1 100 100\n100 100\n100 1 1\n100 100\n100 50 50\n100 99\n100 51 51\n100 99\n99 51 51\n100 99\n') == '0\n5000\n0\n200\n5000\n5000\n4900\n'
    assert solve('1\n18 6 4\n3 4\n') == '31\n'
    print('OK')

if __name__ == '__main__':
    main()
