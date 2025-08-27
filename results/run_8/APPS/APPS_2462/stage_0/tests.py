import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n7\n23\n31\n36\n44\n100\n258\n') == 'NO\nNO\nYES\n6 10 14 1\nYES\n6 10 15 5\nYES\n6 10 15 13\nYES\n6 10 14 70\nYES\n6 10 14 228\n'
    assert solve('1\n15239\n') == 'YES\n6 10 14 15209\n'
    assert solve('1\n78788\n') == 'YES\n6 10 14 78758\n'
    print('OK')

if __name__ == '__main__':
    main()
