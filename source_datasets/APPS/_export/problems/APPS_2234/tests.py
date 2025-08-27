import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n4 0\n5 8\n0 1000000\n0 0\n1 0\n1000000 1000000\n') == '0\n3\n1000000\n0\n1\n0\n'
    assert solve('1\n1000000 0\n') == '0\n'
    assert solve('1\n15 0\n') == '1\n'
    assert solve('1\n3 0\n') == '1\n'
    assert solve('1\n7 0\n') == '1\n'
    assert solve('1\n5 0\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
