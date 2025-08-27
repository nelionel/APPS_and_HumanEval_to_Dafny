import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('01\naaaaaa\n') == '4\n'
    assert solve('001\nkokokokotlin\n') == '2\n'
    assert solve('010\nojwprcaaaaaaaaaab\n') == '0\n'
    assert solve('010\ngvmorcaaaaaaaaaab\n') == '0\n'
    assert solve('010\nugkircaaaaaaaaaab\n') == '0\n'
    assert solve('01\nzbrronwaofovklkopelo\n') == '19\n'
    print('OK')

if __name__ == '__main__':
    main()
