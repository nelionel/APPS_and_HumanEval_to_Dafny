import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 4\n91 94\n92 97\n97 99\n92 94\n93 97\n95 96\n90 100\n') == '3\n3\n0\n4\n'
    assert solve('2 1 1\n1 1\n200000 200000\n90 100\n') == '0\n'
    assert solve('1 1 1\n1 1\n1 1\n') == '1\n'
    assert solve('1 1 1\n200000 200000\n200000 200000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
