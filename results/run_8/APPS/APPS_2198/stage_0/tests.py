import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 3\n.b..bz....\n1 h\n3 c\n9 f\n') == '4\n3\n1\n'
    assert solve('4 4\n.cc.\n2 .\n3 .\n2 a\n1 a\n') == '1\n3\n1\n1\n'
    assert solve('3 3\n...\n1 .\n2 a\n3 b\n') == '2\n0\n0\n'
    assert solve('5 1\n.....\n5 z\n') == '3\n'
    assert solve('1 5\n.\n1 .\n1 w\n1 w\n1 .\n1 .\n') == '0\n0\n0\n0\n0\n'
    assert solve('2 7\nab\n1 w\n2 w\n1 c\n2 .\n2 .\n1 .\n2 b\n') == '0\n0\n0\n0\n0\n1\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
