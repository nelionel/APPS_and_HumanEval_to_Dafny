import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 21\n10 8\n7 4\n3 1\n5 4\n') == '2\n'
    assert solve('4 16\n10 8\n7 4\n3 1\n5 4\n') == '-1\n'
    assert solve('1 1\n2 1\n') == '1\n'
    assert solve('1 1\n3 2\n') == '-1\n'
    assert solve('1 1000000000\n1000000000 999999999\n') == '0\n'
    assert solve('1 999999999\n1000000000 999999999\n') == '1\n'
    assert solve('4 10\n2 1\n2 1\n2 1\n2 1\n') == '0\n'
    assert solve('3 7\n2 1\n2 1\n2 1\n') == '0\n'
    assert solve('1 3\n2 1\n') == '0\n'
    assert solve('1 2\n3 1\n') == '1\n'
    assert solve('2 100\n2 1\n3 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
