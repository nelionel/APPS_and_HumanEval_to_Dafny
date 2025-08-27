import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n-1 0 1\n') == '6'
    assert solve('2 1\n1 0\n') == '1'
    assert solve('1 1\n-1\n') == '2'
    assert solve('1 0\n-1\n') == '0'
    assert solve('1 1\n0\n') == '1'
    assert solve('5 1\n-1 -1 -1 -1 -1\n') == '16512'
    assert solve('5 0\n-1 -1 -1 -1 -1\n') == '16256'
    assert solve('10 1\n1 1 1 1 0 0 0 1 0 0\n') == '185921272'
    assert solve('50 1\n-1 -1 1 0 1 1 0 -1 1 0 -1 -1 0 0 -1 -1 0 1 1 -1 1 0 -1 1 1 -1 -1 -1 1 -1 -1 0 -1 0 -1 0 0 -1 -1 0 1 -1 0 1 -1 1 0 -1 -1 1\n') == '803313751'
    assert solve('20 1\n0 0 -1 0 1 1 1 1 -1 -1 1 1 1 -1 0 0 1 1 1 0\n') == '483548109'
    assert solve('30 0\n1 0 1 1 0 -1 0 1 -1 0 1 -1 0 -1 1 1 -1 1 0 1 0 -1 1 1 0 1 -1 0 1 1\n') == '40673917'
    assert solve('40 1\n-1 1 1 1 0 -1 -1 1 1 -1 1 1 1 0 0 -1 1 0 1 -1 -1 1 0 1 1 0 1 0 0 -1 -1 1 -1 1 1 1 1 0 -1 0\n') == '73320910'
    assert solve('50 1\n-1 -1 0 -1 1 0 1 0 1 -1 -1 0 0 0 -1 0 0 -1 0 1 -1 0 1 -1 1 -1 1 -1 -1 1 -1 -1 0 1 1 0 0 0 1 -1 -1 1 0 0 -1 0 1 1 0 0\n') == '772364444'
    assert solve('50 1\n-1 -1 -1 -1 -1 0 -1 -1 -1 0 1 0 -1 0 1 -1 -1 -1 1 0 1 -1 0 1 0 1 0 0 1 1 -1 1 -1 -1 1 1 -1 -1 0 -1 -1 1 -1 1 -1 1 1 0 0 -1\n') == '279519499'
    assert solve('3 1\n0 -1 -1\n') == '18'
    assert solve('4 0\n1 -1 1 0\n') == '64'
    assert solve('21 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '0'
    assert solve('29 1\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '733922348'
    assert solve('41 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '0'
    assert solve('3 0\n0 0 0\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
