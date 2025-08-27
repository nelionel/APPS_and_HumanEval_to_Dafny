import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\ncbaa\ndaacc\nacacac\n') == 'aac\n'
    assert solve('3\na\naa\nb\n') == '\n'
    print('OK')

if __name__ == '__main__':
    main()
