import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 2 3 6\n2 8 5 10\n') == '15\n'
    assert solve('3\n1 2 3\n1 2 3\n') == '0\n'
    assert solve('1\n0\n1\n') == '0\n'
    assert solve('2\n0 0\n69 6969\n') == '7038\n'
    assert solve('10\n3 3 5 5 6 6 1 2 4 7\n1 1 1 1 1 1 1 1 1 1\n') == '9\n'
    assert solve('10\n206158430208 206162624513 68719476737 137506062337 206162624513 4194305 68719476737 206225539072 137443147777 68719476736\n202243898 470292528 170057449 290025540 127995253 514454151 607963029 768676450 611202521 68834463\n') == '2773043292\n'
    assert solve('2\n0 1\n1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
