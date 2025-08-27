import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n-1 3\n2 1\n3 -2\n') == '13\n'
    assert solve('4\n1 4\n2 1\n3 3\n4 2\n') == '34\n'
    assert solve('10\n19 -11\n-3 -12\n5 3\n3 -15\n8 -14\n-9 -20\n10 -9\n0 2\n-7 17\n6 -6\n') == '7222\n'
    print('OK')

if __name__ == '__main__':
    main()
