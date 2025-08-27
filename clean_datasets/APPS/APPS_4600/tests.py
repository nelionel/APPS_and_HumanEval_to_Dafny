import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5\n1 WA\n1 AC\n2 WA\n2 AC\n2 WA\n') == '2 2\n'
    assert solve('100000 3\n7777 AC\n7777 AC\n7777 AC\n') == '1 0\n'
    assert solve('6 0\n') == '0 0\n'
    print('OK')

if __name__ == '__main__':
    main()
