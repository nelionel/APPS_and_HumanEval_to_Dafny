import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n6\n8\n1 5 6\n1 9 4\n2 4 2\n') == '1'
    assert solve('1 3\n4\n1 5 3\n1 9 4\n4 6 6\n') == '1'
    assert solve('0 2\n1 1000000000 4\n1 1000000000 2\n') == '2'
    assert solve('0 0\n') == '0'
    assert solve('2 3\n4\n6\n1 4 3\n1 5 2\n1 6 5\n') == '2'
    assert solve('0 5\n1 96762320 50510976\n243235878 312125306 50510976\n326016273 338641867 50510976\n385105810 445224816 50510976\n456157384 569789185 50510976\n') == '0'
    assert solve('4 7\n1\n2\n3\n4\n1 1000000000 1\n1 1000000000 2\n1 1000000000 3\n1 1000000000 4\n1 1000000000 5\n1 1000000000 6\n1 1000000000 7\n') == '7'
    assert solve('0 1\n1 999999999 1\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
