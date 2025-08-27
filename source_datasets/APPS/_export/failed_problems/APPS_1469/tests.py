import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '8 10\n1 2 0\n2 3 0\n3 4 0\n1 5 0\n2 6 0\n3 7 0\n4 8 0\n5 6 1\n6 7 1\n7 8 1\n'
    assert solve('5\n') == '5 7\n1 2 0\n2 3 1\n3 4 0\n4 5 0\n2 4 0\n1 3 3\n3 5 1\n'
    assert solve('1000000\n') == '1000000\n'
    assert solve('999999\n') == '999999\n'
    assert solve('524288\n') == '524288\n'
    assert solve('524287\n') == '524287\n'
    assert solve('890123\n') == '890123\n'
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '3\n'
    assert solve('7\n') == '7\n'
    assert solve('6\n') == '6\n'
    assert solve('8\n') == '8\n'
    assert solve('9\n') == '9\n'
    assert solve('10\n') == '10\n'
    assert solve('887726\n') == '887726\n'
    assert solve('314159\n') == '314159\n'
    assert solve('10239\n') == '10239\n'
    assert solve('997263\n') == '997263\n'
    assert solve('233557\n') == '233557\n'
    assert solve('1000\n') == '1000\n'
    print('OK')

if __name__ == '__main__':
    main()
