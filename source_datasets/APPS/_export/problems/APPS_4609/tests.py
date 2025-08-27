import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n6\n2\n6\n') == '1\n'
    assert solve('4\n2\n5\n5\n2\n') == '0\n'
    assert solve('6\n12\n22\n16\n22\n18\n12\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
