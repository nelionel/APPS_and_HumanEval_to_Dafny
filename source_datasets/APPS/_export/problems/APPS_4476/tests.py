import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 3\n10 10\n2 4\n7 4\n9 3\n') == '1\n0\n2\n2\n1\n'
    assert solve('1\n19260817 114514\n') == '2\n'
    assert solve('1\n484887 54\n') == '2\n'
    assert solve('1\n55678978 55678978\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
