import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 1 3\n1 0 2\n3 2 0\n') == '3\n'
    assert solve('3\n0 1 3\n1 0 1\n3 1 0\n') == '-1\n'
    assert solve('5\n0 21 18 11 28\n21 0 13 10 26\n18 13 0 23 13\n11 10 23 0 17\n28 26 13 17 0\n') == '82\n'
    assert solve('3\n0 1000000000 1000000000\n1000000000 0 1000000000\n1000000000 1000000000 0\n') == '3000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
