import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1 2\n1 2 1 1\n') == '0\n'
    assert solve('4 1 1\n1 1 2 1\n') == '2\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('2 1 2\n2 2\n') == '0\n'
    assert solve('5 1 3\n1 2 2 2 1\n') == '1\n'
    assert solve('7 6 1\n1 1 1 1 1 1 1\n') == '0\n'
    assert solve('10 2 1\n2 1 2 2 2 2 1 2 1 2\n') == '13\n'
    assert solve('20 4 3\n2 2 2 2 2 2 2 2 1 2 1 1 2 2 1 2 2 2 1 2\n') == '25\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('1 1 1\n2\n') == '0\n'
    assert solve('1 200000 200000\n2\n') == '0\n'
    assert solve('30 10 10\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2\n') == '20\n'
    assert solve('4 1 2\n1 1 1 2\n') == '2\n'
    assert solve('6 2 3\n1 2 1 1 1 2\n') == '2\n'
    assert solve('6 1 4\n1 1 1 1 1 2\n') == '2\n'
    assert solve('6 1 3\n1 1 1 1 2 2\n') == '4\n'
    assert solve('6 1 3\n1 1 1 1 1 2\n') == '2\n'
    assert solve('6 4 2\n2 1 2 2 1 1\n') == '2\n'
    assert solve('3 10 1\n2 2 2\n') == '4\n'
    assert solve('5 1 3\n1 1 1 1 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
