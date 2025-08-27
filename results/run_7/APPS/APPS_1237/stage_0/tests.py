import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 7\n2 1\n3 8\n5 2\n') == '11\n'
    assert solve('5 10\n2 77\n3 33\n8 21\n9 12\n10 64\n') == '79\n'
    assert solve('1 1000\n1000 1000\n') == '2000\n'
    assert solve('1 1\n1 1\n') == '2\n'
    assert solve('1 1000\n1 1\n') == '1000\n'
    assert solve('1 1000\n1 1000\n') == '1001\n'
    assert solve('100 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '2\n'
    assert solve('2 7\n6 3\n1 5\n') == '9\n'
    assert solve('2 100\n99 2\n1 10\n') == '101\n'
    assert solve('5 5\n1 1\n2 1\n3 1\n4 1\n5 1\n') == '6\n'
    assert solve('3 7\n1 6\n5 5\n6 1\n') == '10\n'
    assert solve('2 100\n4 100\n7 99\n') == '106\n'
    assert solve('2 10\n9 3\n1 4\n') == '12\n'
    assert solve('2 5\n4 4\n5 4\n') == '9\n'
    assert solve('2 10\n9 10\n6 11\n') == '19\n'
    assert solve('2 100\n99 9\n1 10\n') == '108\n'
    assert solve('2 7\n3 5\n7 4\n') == '11\n'
    assert solve('4 4\n4 6\n4 8\n1 7\n2 9\n') == '12\n'
    assert solve('2 1000\n1 2\n1000 1\n') == '1001\n'
    assert solve('2 20\n1 1\n2 2\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
