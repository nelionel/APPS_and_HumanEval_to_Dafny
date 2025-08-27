import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2\n<>\n3\n><<\n1\n>\n') == '1\n0\n0\n'
    assert solve('13\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n') == '0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n'
    assert solve('14\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n>\n1\n<\n') == '0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n'
    assert solve('1\n9\n>>>>>>>><\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
