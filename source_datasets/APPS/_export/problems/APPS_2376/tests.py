import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6\n2 1\n3 4\n4 10\n3 4\n') == '11\n'
    assert solve('4 6\n2 1\n3 7\n4 10\n3 6\n') == '13\n'
    assert solve('4 10\n1 100\n1 100\n1 100\n1 100\n') == '400\n'
    assert solve('4 1\n10 100\n10 100\n10 100\n10 100\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
