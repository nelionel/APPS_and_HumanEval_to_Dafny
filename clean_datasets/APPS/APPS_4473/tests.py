import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n5 2 3\n100 1 4\n1 10 5\n1000000000 1 6\n1 1 1000000000\n1 1 999999999\n') == '8\n198\n-17\n2999999997\n0\n1\n'
    assert solve('1\n19280817 1 1\n') == '19280817\n'
    assert solve('1\n598 56 799\n') == '216856\n'
    assert solve('1\n599 56 799\n') == '217256\n'
    print('OK')

if __name__ == '__main__':
    main()
