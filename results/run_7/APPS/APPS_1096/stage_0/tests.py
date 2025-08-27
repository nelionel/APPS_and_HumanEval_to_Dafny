import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('e4\n') == '8\n'
    assert solve('a1\n') == '3\n'
    assert solve('h8\n') == '3\n'
    assert solve('a4\n') == '5\n'
    assert solve('g7\n') == '8\n'
    assert solve('e1\n') == '5\n'
    assert solve('b2\n') == '8\n'
    assert solve('c7\n') == '8\n'
    assert solve('h6\n') == '5\n'
    assert solve('c8\n') == '5\n'
    assert solve('h2\n') == '5\n'
    assert solve('h5\n') == '5\n'
    assert solve('a8\n') == '3\n'
    assert solve('f8\n') == '5\n'
    assert solve('h1\n') == '3\n'
    assert solve('f2\n') == '8\n'
    assert solve('e8\n') == '5\n'
    assert solve('h3\n') == '5\n'
    assert solve('b8\n') == '5\n'
    assert solve('g8\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
