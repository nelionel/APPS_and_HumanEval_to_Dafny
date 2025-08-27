import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3 7\n4 12\n2 1000000000\n7 97\n1000000000 1000000000\n2 1\n') == '10\n15\n1999999999\n113\n1000000001\n1\n'
    assert solve('7\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n2 1\n') == '1\n1\n1\n1\n1\n1\n1\n'
    assert solve('1\n841 4832526\n') == '4838279\n'
    print('OK')

if __name__ == '__main__':
    main()
