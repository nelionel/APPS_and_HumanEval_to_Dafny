import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == 'Hello World\n'
    assert solve('2\n3\n5\n') == '8\n'
    assert solve('2\n1\n1\n') == '2\n'
    assert solve('2\n8\n5\n') == '13\n'
    assert solve('2\n9\n9\n') == '18\n'
    assert solve('2\n5\n6\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
