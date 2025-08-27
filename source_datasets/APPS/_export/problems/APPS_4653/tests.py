import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 2\n19 4\n12 7\n6 2\n100000 50010\n') == '5\n18\n10\n6\n75015\n'
    assert solve('1\n1233212 4\n') == '1233212\n'
    print('OK')

if __name__ == '__main__':
    main()
