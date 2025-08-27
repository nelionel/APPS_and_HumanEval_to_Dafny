import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2\n') == '2\n'
    assert solve('2 3 4\n') == '3\n'
    assert solve('1 10 5\n') == '5\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('10 1 7\n') == '7\n'
    assert solve('10 10 33\n') == '14\n'
    assert solve('500000 500000 1\n') == '1\n'
    assert solve('500000 500000 250000000000\n') == '250000000000\n'
    assert solve('3 3 1\n') == '1\n'
    assert solve('3 3 2\n') == '2\n'
    assert solve('3 3 3\n') == '2\n'
    assert solve('3 3 5\n') == '3\n'
    assert solve('3 3 8\n') == '6\n'
    assert solve('3 3 9\n') == '9\n'
    assert solve('1 500000 74747\n') == '74747\n'
    assert solve('500000 1 47474\n') == '47474\n'
    assert solve('499975 499981 12345\n') == '1634\n'
    assert solve('499997 499989 248758432143\n') == '225563648440\n'
    assert solve('5 1 2\n') == '2\n'
    assert solve('2 2 4\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
