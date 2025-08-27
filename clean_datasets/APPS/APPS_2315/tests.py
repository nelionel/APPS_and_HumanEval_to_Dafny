import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 10\n3 14\n1 10\n') == '1 2\n3 6\n1 2\n'
    assert solve('3\n6969 696969\n6969 696969\n6969 696969\n') == '6969 13938\n6969 13938\n6969 13938\n'
    assert solve('1\n696969 100000000\n') == '696969 1393938\n'
    assert solve('1\n69696969 998244353\n') == '69696969 139393938\n'
    print('OK')

if __name__ == '__main__':
    main()
