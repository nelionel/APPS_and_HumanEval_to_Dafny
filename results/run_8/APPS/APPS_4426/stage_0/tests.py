import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('SAT\n') == '1\n'
    assert solve('SUN\n') == '7\n'
    assert solve('FRI\n') == '2\n'
    assert solve('MON\n') == '6\n'
    assert solve('THU\n') == '3\n'
    assert solve('TUE\n') == '5\n'
    assert solve('WED\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
