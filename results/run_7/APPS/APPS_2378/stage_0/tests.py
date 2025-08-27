import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2\n2 3\n') == '125000001\n'
    assert solve('4\n1 2\n2 3\n3 4\n') == '375000003\n'
    assert solve('4\n1 2\n1 3\n1 4\n') == '250000002\n'
    assert solve('7\n4 7\n3 1\n2 6\n5 2\n7 1\n2 7\n') == '570312505\n'
    print('OK')

if __name__ == '__main__':
    main()
