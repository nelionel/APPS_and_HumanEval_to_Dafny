import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n3 7\n') == '2\n'
    assert solve('4\n13 13\n7 11\n7 11\n2017 2017\n') == '1\n0\n0\n1\n'
    assert solve('6\n1 53\n13 91\n37 55\n19 51\n73 91\n13 49\n') == '4\n4\n1\n1\n1\n2\n'
    print('OK')

if __name__ == '__main__':
    main()
