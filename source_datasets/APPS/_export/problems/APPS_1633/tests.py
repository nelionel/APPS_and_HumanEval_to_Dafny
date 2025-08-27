import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 4\n1 1\n1 2\n2 1\n2 2\n') == '4\n'
    assert solve('2 3 6\n2 3\n2 2\n1 3\n2 2\n1 2\n1 1\n') == '5\n'
    assert solve('5 3 7\n2 3\n1 2\n1 1\n4 1\n3 1\n5 3\n3 2\n') == '0\n'
    assert solve('3 3 11\n2 1\n3 1\n1 1\n1 3\n1 2\n2 3\n3 3\n3 2\n2 2\n1 3\n3 3\n') == '9\n'
    assert solve('2 2 5\n1 1\n2 1\n2 1\n1 2\n2 2\n') == '5\n'
    assert solve('518 518 10\n37 97\n47 278\n17 467\n158 66\n483 351\n83 123\n285 219\n513 187\n380 75\n304 352\n') == '0\n'
    assert solve('1 1 5\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '0\n'
    assert solve('1 5 5\n1 1\n1 2\n1 3\n1 4\n1 5\n') == '0\n'
    assert solve('5 1 5\n1 1\n2 1\n3 1\n4 1\n5 1\n') == '0\n'
    assert solve('1 1 1\n1 1\n') == '0\n'
    assert solve('10 10 4\n5 9\n6 9\n6 10\n5 10\n') == '4\n'
    assert solve('1000 1000 4\n999 999\n999 1000\n1000 999\n1000 1000\n') == '4\n'
    assert solve('2 3 5\n2 3\n1 3\n1 2\n1 1\n2 2\n') == '5\n'
    assert solve('1000 1000 4\n1000 1000\n999 999\n1000 999\n999 1000\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
