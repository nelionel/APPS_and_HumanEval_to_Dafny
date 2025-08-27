import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n7 5 12345\n5 0 4\n10 5 15\n17 8 54321\n499999993 9 1000000000\n10 5 187\n2 0 999999999\n') == '12339\n0\n15\n54306\n999999995\n185\n999999998\n'
    assert solve('1\n1000000000 0 999999999\n') == '0\n'
    assert solve('1\n43284 1 33424242\n') == '33415249\n'
    assert solve('1\n31 2 104\n') == '95\n'
    assert solve('1\n943643 1 23522222\n') == '22647433\n'
    assert solve('1\n4452384 1 3573842\n') == '1\n'
    assert solve('1\n33 6 100\n') == '72\n'
    print('OK')

if __name__ == '__main__':
    main()
