import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == 'I hate it\n'
    assert solve('2\n') == 'I hate that I love it\n'
    assert solve('3\n') == 'I hate that I love that I hate it\n'
    assert solve('4\n') == 'I hate that I love that I hate that I love it\n'
    assert solve('5\n') == 'I hate that I love that I hate that I love that I hate it\n'
    assert solve('10\n') == 'I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love it\n'
    assert solve('18\n') == 'I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love it\n'
    assert solve('19\n') == 'I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate it\n'
    assert solve('33\n') == 'I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate it\n'
    assert solve('34\n') == 'I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love that I hate that I love it\n'
    print('OK')

if __name__ == '__main__':
    main()
