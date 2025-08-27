import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 4 5 9\n4\n2 4 11 12') == '5\n9\n11\n12'
    assert solve('2\n8 -10\n3\n5 6 7') == '-10\n5\n6\n7\n8'
    print('OK')

if __name__ == '__main__':
    main()
