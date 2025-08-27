import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 7 1 6\n1 2 2\n1 3 10\n2 3 7\n2 4 8\n3 5 3\n4 5 2\n5 6 1\n') == 'YES\nCAN 2\nCAN 1\nCAN 1\nCAN 1\nCAN 1\nYES\n'
    assert solve('3 3 1 3\n1 2 10\n2 3 10\n1 3 100\n') == 'YES\nYES\nCAN 81\n'
    assert solve('2 2 1 2\n1 2 1\n1 2 2\n') == 'YES\nNO\n'
    assert solve('2 1 1 2\n1 2 1\n') == 'YES\n'
    assert solve('3 3 1 3\n1 2 10\n2 3 10\n1 3 19\n') == 'CAN 2\nCAN 2\nYES\n'
    assert solve('4 3 1 4\n1 2 1\n2 3 1\n3 4 1\n') == 'YES\nYES\nYES\n'
    assert solve('4 4 1 4\n1 2 1\n2 3 1\n3 4 1\n1 3 2\n') == 'NO\nNO\nYES\nCAN 1\n'
    assert solve('4 4 1 4\n1 2 1\n2 3 1\n3 4 1\n1 3 1\n') == 'NO\nNO\nYES\nYES\n'
    assert solve('6 6 1 6\n1 2 2\n2 3 4\n2 4 3\n3 5 2\n4 5 3\n5 6 10\n') == 'YES\nCAN 1\nCAN 1\nCAN 1\nCAN 1\nYES\n'
    assert solve('6 6 1 6\n1 2 2\n2 3 3\n2 4 3\n3 5 2\n4 5 3\n5 6 10\n') == 'YES\nYES\nCAN 2\nYES\nCAN 2\nYES\n'
    assert solve('2 1 1 2\n1 2 1\n') == 'YES\n'
    assert solve('2 2 1 2\n1 2 6\n1 2 6\n') == 'CAN 1\nCAN 1\n'
    assert solve('2 3 1 2\n1 2 7\n1 2 7\n1 2 7\n') == 'CAN 1\nCAN 1\nCAN 1\n'
    assert solve('2 10 1 2\n1 2 5\n1 2 5\n1 2 7\n1 2 5\n1 2 6\n1 2 5\n1 2 5\n1 2 6\n1 2 5\n1 2 6\n') == 'CAN 1\nCAN 1\nCAN 3\nCAN 1\nCAN 2\nCAN 1\nCAN 1\nCAN 2\nCAN 1\nCAN 2\n'
    assert solve('3 2 1 2\n3 2 3\n1 3 6\n') == 'YES\nYES\n'
    assert solve('3 3 1 3\n2 3 7\n2 3 7\n1 2 6\n') == 'CAN 1\nCAN 1\nYES\n'
    assert solve('3 4 3 1\n2 1 4\n2 1 2\n3 2 1\n2 1 2\n') == 'CAN 3\nCAN 1\nYES\nCAN 1\n'
    assert solve('3 5 1 2\n1 3 3\n1 2 9\n3 2 6\n1 2 10\n1 3 3\n') == 'CAN 1\nCAN 1\nCAN 1\nCAN 2\nCAN 1\n'
    assert solve('3 7 1 3\n1 3 11\n1 3 12\n1 2 2\n1 3 11\n1 2 2\n2 3 9\n2 3 9\n') == 'CAN 1\nCAN 2\nCAN 1\nCAN 1\nCAN 1\nCAN 1\nCAN 1\n'
    assert solve('5 7 3 2\n5 4 8\n3 1 2\n1 2 20\n1 5 8\n4 2 4\n1 5 8\n5 4 9\n') == 'CAN 1\nYES\nCAN 1\nCAN 1\nCAN 1\nCAN 1\nCAN 2\n'
    print('OK')

if __name__ == '__main__':
    main()
