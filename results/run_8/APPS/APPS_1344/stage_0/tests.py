import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 7 2 11 15\n') == '3\n'
    assert solve('6\n100 100 100 100 100 100\n') == '1\n'
    assert solve('3\n1 2 3\n') == '3\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('10\n802030518 598196518 640274071 983359971 71550121 96204862 799843967 446173607 796619138 402690754\n') == '3\n'
    assert solve('2\n2 1\n') == '1\n'
    assert solve('5\n1 2 3 3 4\n') == '3\n'
    assert solve('4\n1 2 2 3\n') == '2\n'
    assert solve('3\n2 1 1\n') == '1\n'
    assert solve('3\n1 2 1\n') == '2\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('3\n1 1 2\n') == '2\n'
    assert solve('11\n1 2 3 1 2 3 2 1 2 3 4\n') == '4\n'
    assert solve('9\n1 2 3 4 5 6 7 8 9\n') == '9\n'
    assert solve('9\n1 1 1 1 1 1 1 1 1\n') == '1\n'
    assert solve('3\n3 2 1\n') == '1\n'
    assert solve('7\n1 2 3 4 5 6 7\n') == '7\n'
    assert solve('1\n1234394\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
