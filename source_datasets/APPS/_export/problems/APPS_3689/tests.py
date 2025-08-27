import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n353\n') == '3\n353\n'
    assert solve('4 2\n1234\n') == '4\n1313\n'
    assert solve('5 4\n99999\n') == '5\n99999\n'
    assert solve('5 4\n41242\n') == '5\n41244\n'
    assert solve('5 2\n16161\n') == '5\n16161\n'
    assert solve('2 1\n33\n') == '2\n33\n'
    assert solve('2 1\n99\n') == '2\n99\n'
    assert solve('2 1\n31\n') == '2\n33\n'
    assert solve('2 1\n33\n') == '2\n33\n'
    assert solve('5 1\n99999\n') == '5\n99999\n'
    assert solve('5 1\n26550\n') == '5\n33333\n'
    assert solve('5 1\n22222\n') == '5\n22222\n'
    assert solve('5 2\n99999\n') == '5\n99999\n'
    assert solve('5 2\n16137\n') == '5\n16161\n'
    assert solve('5 3\n99999\n') == '5\n99999\n'
    assert solve('5 3\n91471\n') == '5\n91491\n'
    assert solve('5 3\n91491\n') == '5\n91491\n'
    assert solve('5 4\n41244\n') == '5\n41244\n'
    assert solve('3 2\n192\n') == '3\n202\n'
    assert solve('6 2\n333423\n') == '6\n343434\n'
    print('OK')

if __name__ == '__main__':
    main()
