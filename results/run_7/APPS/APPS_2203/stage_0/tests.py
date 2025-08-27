import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n3 4 6 0\n') == '7'
    assert solve('4 3\n4 10 14 1\n3 6 6 0\n2 3 3 1\n') == '14'
    assert solve('4 2\n3 4 6 1\n4 12 15 1\n') == 'Data not sufficient!'
    assert solve('4 2\n3 4 5 1\n2 3 3 1\n') == 'Game cheated!'
    assert solve('1 0\n') == '1'
    assert solve('1 1\n1 1 1 0\n') == 'Game cheated!'
    print('OK')

if __name__ == '__main__':
    main()
