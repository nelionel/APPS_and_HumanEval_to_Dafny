import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5 2\n3 2 3 4\n.....\n.@..@\n..@..\n') == '5\n'
    assert solve('1 6 4\n1 1 1 6\n......\n') == '2\n'
    assert solve('3 3 1\n2 1 2 3\n.@.\n.@.\n.@.\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
