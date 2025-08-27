import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '2\n1\n1\n'
    assert solve('5\n1 1 5 1 1\n') == '2\n2\n2\n2\n2\n'
    assert solve('1\n167959139\n') == '2\n'
    assert solve('10\n802030518 598196518 640274071 983359971 71550121 96204862 799843967 446173607 796619138 402690754\n') == '1\n2\n2\n2\n2\n1\n1\n1\n2\n1\n'
    assert solve('1\n1\n') == '2\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('2\n2 4\n') == '1\n2\n'
    assert solve('2\n1 1\n') == '2\n2\n'
    assert solve('2\n1 2\n') == '2\n1\n'
    assert solve('2\n2 1\n') == '1\n1\n'
    assert solve('3\n1 3 1\n') == '2\n2\n2\n'
    assert solve('3\n1 2 1\n') == '2\n1\n1\n'
    assert solve('3\n2 1 1\n') == '1\n1\n1\n'
    assert solve('3\n1 1 2\n') == '2\n2\n1\n'
    assert solve('10\n9 8 5 4 1 1 2 1 1 1\n') == '2\n1\n1\n2\n2\n2\n1\n1\n1\n1\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('2\n3 3\n') == '2\n2\n'
    assert solve('5\n2 2 2 1 1\n') == '1\n2\n1\n1\n1\n'
    assert solve('5\n1 1 1 2 1\n') == '2\n2\n2\n1\n1\n'
    assert solve('5\n2 1 1 1 1\n') == '1\n1\n1\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
