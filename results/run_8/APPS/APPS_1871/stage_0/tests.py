import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n4 1\n') == '11\n'
    assert solve('4 2\n5 1 2 1\n') == '10\n'
    assert solve('3 3\n1 1 1\n') == '6\n'
    assert solve('20 4\n1 1 3 5 5 1 3 4 2 5 2 4 3 1 3 3 3 3 4 3\n') == '65\n'
    assert solve('20 10\n6 6 1 2 6 4 5 3 6 5 4 5 6 5 4 6 6 2 3 3\n') == '196\n'
    assert solve('1 1\n9273\n') == '9273\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('1 2\n1\n') == '2\n'
    assert solve('1 2\n2\n') == '4\n'
    assert solve('2 1\n1 2\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
