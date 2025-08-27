import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n30\n60\n90\n') == 'NO\nYES\nYES\n'
    assert solve('6\n1\n2\n3\n170\n179\n25\n') == 'NO\nNO\nNO\nYES\nYES\nNO\n'
    print('OK')

if __name__ == '__main__':
    main()
