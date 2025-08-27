import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aca\naccc\nca\n') == 'A\n'
    assert solve('abcb\naacb\nbccc\n') == 'C\n'
    print('OK')

if __name__ == '__main__':
    main()
