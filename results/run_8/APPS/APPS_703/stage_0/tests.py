import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 10 3 3\n') == '2\n'
    assert solve('3 10 1 3\n') == '3\n'
    assert solve('100 100 1 1000\n') == '1\n'
    assert solve('5 347 20 1\n') == '327\n'
    assert solve('6 978 10 5\n') == '186\n'
    assert solve('6 856 50 35\n') == '5\n'
    assert solve('8 399 13 36\n') == '2\n'
    assert solve('4 787 48 4\n') == '149\n'
    assert solve('4 714 7 6\n') == '112\n'
    assert solve('7 915 12 24\n') == '27\n'
    assert solve('8 995 3 28\n') == '33\n'
    assert solve('10 267 4 48\n') == '2\n'
    assert solve('10 697 1 34\n') == '20\n'
    assert solve('7 897 49 42\n') == '4\n'
    assert solve('10 849 3 28\n') == '28\n'
    assert solve('477 492 438 690\n') == '1\n'
    assert solve('461 790 518 105\n') == '1\n'
    assert solve('510 996 830 417\n') == '1\n'
    assert solve('763 193 388 346\n') == '1\n'
    assert solve('958 380 405 434\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
