import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 2 3\n1 3 2\n') == 'YES\nabb\n'
    assert solve('5 4\n1 3 2 4 5\n2 3 5 1 4\n') == 'NO\n'
    assert solve('3 2\n3 1 2\n3 2 1\n') == 'YES\nbba\n'
    assert solve('6 5\n5 6 1 2 3 4\n6 5 1 2 3 4\n') == 'YES\nbcdeaa\n'
    assert solve('5 2\n5 2 4 3 1\n5 4 3 1 2\n') == 'YES\nbbbba\n'
    print('OK')

if __name__ == '__main__':
    main()
