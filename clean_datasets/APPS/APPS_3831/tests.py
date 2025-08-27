import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4 5\n4 5\n4 10\n') == '16\n9 9 10 \n'
    assert solve('4\n1 100\n100 1\n1 100\n100 1\n') == '202\n101 101 101 101 \n'
    assert solve('3\n1 1\n100 100\n1 1\n') == '-1\n'
    assert solve('10\n21005 10850\n27020 13372\n28183 3724\n22874 13564\n27446 11493\n22522 10012\n24819 11529\n24166 11084\n24539 9211\n24152 9235\n') == '71869\n31855 31856 31857 31858 31859 31860 31861 31862 31863 31864 \n'
    assert solve('1\n1 0\n') == '0\n1 \n'
    assert solve('1\n1 1000000\n') == '1000000\n1000001 \n'
    assert solve('1\n1000000 1000000\n') == '1000000\n2000000 \n'
    assert solve('1\n1 0\n') == '0\n1 \n'
    assert solve('1\n1 0\n') == '0\n1 \n'
    assert solve('1\n1 1\n') == '1\n2 \n'
    assert solve('2\n2 2\n1 1\n') == '2\n3 2 \n'
    assert solve('2\n2 0\n1 0\n') == '0\n2 1 \n'
    assert solve('2\n2 1\n2 2\n') == '3\n3 4 \n'
    assert solve('3\n1 3\n2 1\n3 0\n') == '4\n4 3 3 \n'
    assert solve('3\n1 3\n1 3\n2 1\n') == '7\n4 4 3 \n'
    assert solve('3\n3 3\n2 0\n1 2\n') == '2\n3 2 3 \n'
    assert solve('4\n1 3\n2 3\n3 1\n1 0\n') == '-1\n'
    assert solve('4\n1 2\n4 2\n4 2\n4 2\n') == '5\n3 4 5 6 \n'
    assert solve('4\n1 3\n1 4\n2 0\n4 1\n') == '-1\n'
    assert solve('5\n3 5\n4 5\n1 0\n2 3\n1 1\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
