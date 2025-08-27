import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == '3333\n'
    assert solve('7 7\n') == '7777777\n'
    assert solve('1 1\n') == '1\n'
    assert solve('9 1\n') == '111111111\n'
    assert solve('6 8\n') == '66666666\n'
    assert solve('5 4\n') == '44444\n'
    print('OK')

if __name__ == '__main__':
    main()
