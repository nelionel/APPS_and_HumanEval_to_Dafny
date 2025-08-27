import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n1\n') == '-1\n'
    assert solve('2\n1 2\n') == '-1\n'
    assert solve('4\n1 2 3 4\n') == '1 2\n'
    assert solve('3\n1 1 1\n') == '-1\n'
    assert solve('3\n1 2 2\n') == '1 2\n'
    assert solve('5\n1 1 1 1 2\n') == '2 5\n'
    assert solve('6\n1 2 3 3 2 1\n') == '1 2\n'
    assert solve('7\n6 5 4 3 2 1 0\n') == '1 2\n'
    assert solve('10\n1 2 1 2 1 2 1 2 1 2\n') == '1 2\n'
    assert solve('11\n1 1 1 1 1 2 2 2 2 2 1\n') == '1 6\n'
    assert solve('3\n1 2 1\n') == '-1\n'
    assert solve('4\n562617869 961148050 596819899 951133776\n') == '1 2\n'
    assert solve('4\n562617869 596819899 951133776 961148050\n') == '1 2\n'
    assert solve('4\n961148050 951133776 596819899 562617869\n') == '1 2\n'
    assert solve('4\n596819899 562617869 951133776 961148050\n') == '1 3\n'
    assert solve('4\n562617869 596819899 951133776 0\n') == '1 2\n'
    assert solve('4\n951133776 961148050 596819899 562617869\n') == '1 3\n'
    assert solve('4\n961148050 951133776 596819899 0\n') == '1 2\n'
    assert solve('4\n562617869 562617869 562617869 562617869\n') == '-1\n'
    assert solve('4\n961148050 961148050 562617869 961148050\n') == '2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
