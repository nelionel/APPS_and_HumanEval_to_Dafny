import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 3\n1 3\n3 8\n') == '6 2 1 \n'
    assert solve('3\n1 3\n2 4\n5 7\n') == '5 2 0 \n'
    assert solve('1\n0 1000000000000000000\n') == '1000000000000000001 \n'
    print('OK')

if __name__ == '__main__':
    main()
