import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 4 5 2\n') == '8\n'
    assert solve('30 9 4 1\n') == '4\n'
    assert solve('2 2 1 1\n') == '1\n'
    assert solve('42 20 5 29\n') == '5\n'
    assert solve('1000000000000000000 135 1000000000000000 1000\n') == '8325624421831635\n'
    assert solve('100 33 100 100\n') == '100\n'
    assert solve('1000000000 1000000000 1000000000 1000\n') == '1000000000\n'
    assert solve('1000000000 32428 1000000000 1000\n') == '1000000000\n'
    assert solve('1000000000 324934 1000 1000\n') == '4000\n'
    assert solve('1000000000000000000 32400093004 10000000 1000\n') == '40000000\n'
    assert solve('885 2 160 842\n') == '504\n'
    assert solve('216 137 202 208\n') == '202\n'
    assert solve('72 66 28 9\n') == '28\n'
    assert solve('294 4 13 8\n') == '80\n'
    assert solve('9 2 2 3\n') == '4\n'
    assert solve('31 3 2 8\n') == '10\n'
    assert solve('104 2 5 11\n') == '50\n'
    assert solve('1000000000000000000 1000000000000000000 1000 1000\n') == '1000\n'
    assert solve('1000000000000000000 100000000000000000 1 1000\n') == '10\n'
    assert solve('23925738098196565 23925738098196565 23925738098196565 1000\n') == '23925738098196565\n'
    print('OK')

if __name__ == '__main__':
    main()
