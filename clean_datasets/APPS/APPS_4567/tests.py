import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5\n10\n15\n') == '25\n'
    assert solve('3\n10\n10\n15\n') == '35\n'
    assert solve('3\n10\n20\n30\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
