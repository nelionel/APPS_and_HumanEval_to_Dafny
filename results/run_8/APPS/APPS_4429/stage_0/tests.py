import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 2 3\n100 100 100\n50 49 49\n10 30 20\n1 1000000000 1000000000\n') == 'YES\n2 2 3\nYES\n100 100 100\nNO\nNO\nYES\n1 1 1000000000\n'
    assert solve('2\n5 7 7\n6 7 3\n') == 'YES\n5 5 7\nNO\n'
    assert solve('1\n127869 127869 127869\n') == 'YES\n127869 127869 127869\n'
    assert solve('1\n12789 12789 12789\n') == 'YES\n12789 12789 12789\n'
    assert solve('1\n78738 78738 78738\n') == 'YES\n78738 78738 78738\n'
    assert solve('1\n78788 78788 78788\n') == 'YES\n78788 78788 78788\n'
    print('OK')

if __name__ == '__main__':
    main()
