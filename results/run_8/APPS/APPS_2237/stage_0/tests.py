import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3') == '2\n0 1 3 2'
    assert solve('2\n2 3') == '2\n0 2 1 3'
    assert solve('4\n1 2 3 4') == '3\n0 1 3 2 6 7 5 4'
    assert solve('2\n2 4') == '0\n0'
    assert solve('1\n20') == '0\n0'
    assert solve('1\n1') == '1\n0 1'
    print('OK')

if __name__ == '__main__':
    main()
