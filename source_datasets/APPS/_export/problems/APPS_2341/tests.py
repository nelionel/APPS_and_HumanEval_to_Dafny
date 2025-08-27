import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\naaa\naaa\naaa\n') == '10\n'
    assert solve('3 4\nabab\nbaba\nabab\n') == '12\n'
    assert solve('5 5\nzbacg\nbaaac\naaaaa\neaaad\nweadd\n') == '31\n'
    assert solve('1 1\nn\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
