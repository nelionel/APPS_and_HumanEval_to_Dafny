import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 2\n') == '6\n'
    assert solve('3 5\n') == '-1\n'
    assert solve('29 7\n') == '21\n'
    assert solve('2 2\n') == '2\n'
    assert solve('1 2\n') == '-1\n'
    assert solve('10000 2\n') == '5000\n'
    assert solve('10000 3\n') == '5001\n'
    assert solve('10000 10\n') == '5000\n'
    assert solve('9999 3\n') == '5001\n'
    assert solve('9999 2\n') == '5000\n'
    assert solve('9999 10\n') == '5000\n'
    assert solve('9999 9\n') == '5004\n'
    assert solve('18 10\n') == '10\n'
    assert solve('19 10\n') == '10\n'
    assert solve('20 10\n') == '10\n'
    assert solve('21 10\n') == '20\n'
    assert solve('7688 5\n') == '3845\n'
    assert solve('4608 5\n') == '2305\n'
    assert solve('3979 2\n') == '1990\n'
    assert solve('9985 6\n') == '4998\n'
    print('OK')

if __name__ == '__main__':
    main()
