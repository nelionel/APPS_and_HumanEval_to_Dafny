import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 1 1 2 1 1\n6\n+ 2\n+ 1\n- 1\n+ 2\n- 1\n+ 2\n') == 'NO\nYES\nNO\nNO\nNO\nYES\n'
    assert solve('10\n5 1 5 1 4 4 2 2 4 4\n15\n- 1\n- 4\n+ 2\n+ 2\n- 5\n- 5\n- 4\n- 4\n+ 10\n+ 10\n+ 10\n+ 10\n- 2\n+ 1\n- 4\n') == 'YES\nNO\nNO\nYES\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nYES\nNO\nYES\nYES\n'
    assert solve('1\n1\n34\n- 1\n+ 1\n+ 1\n+ 1\n+ 1\n+ 1\n+ 1\n+ 1\n+ 1\n+ 1\n- 1\n- 1\n- 1\n- 1\n- 1\n+ 2\n+ 2\n+ 2\n+ 2\n- 1\n+ 2\n+ 2\n- 1\n+ 2\n- 1\n+ 3\n+ 3\n+ 1\n- 2\n- 2\n- 2\n- 2\n+ 1\n+ 3\n') == 'NO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nYES\nYES\nYES\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nYES\nNO\nNO\nYES\nYES\nYES\nNO\nNO\nYES\nYES\nYES\nYES\nYES\nNO\nNO\nNO\n'
    assert solve('11\n1 1 1 1 1 1 2 2 2 2 2\n1\n+ 2\n') == 'YES\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n1\n+ 1\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
