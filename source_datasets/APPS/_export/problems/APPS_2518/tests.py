import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5 3\n8\n7\n4\n2\n') == '2\n'
    assert solve('2 10 4\n20\n20\n') == '4\n'
    assert solve('5 2 1\n900000000\n900000000\n1000000000\n1000000000\n1000000000\n') == '800000000\n'
    print('OK')

if __name__ == '__main__':
    main()
