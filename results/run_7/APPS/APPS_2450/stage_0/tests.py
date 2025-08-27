import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 10 1\n.\n1 2 10 1\n..\n2 1 10 1\n.\n.\n3 3 3 7\n..*\n*..\n.*.\n') == '10\n1\n20\n18\n'
    assert solve('1\n3 3 2 4\n**.\n***\n***\n') == '2\n'
    assert solve('1\n9 9 9 9\n.........\n.........\n.........\n.........\n.........\n.........\n.........\n.........\n.........\n') == '405\n'
    print('OK')

if __name__ == '__main__':
    main()
