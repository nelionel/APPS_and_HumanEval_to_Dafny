import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1\n2 motarack\n2 mike\n1\n2 light\n') == '2\n'
    assert solve('4 3\n1\n2 alice\n2 bob\n2 tanyaromanova\n') == '1\n'
    assert solve('6 4\n1\n2 a\n2 b\n1\n2 c\n2 d\n') == '2\n'
    assert solve('61 1\n1\n2 wrlcjfswnc\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == '1\n'
    assert solve('2 1\n1\n2 cf\n') == '1\n'
    assert solve('64 2\n1\n1\n2 csxom\n1\n2 csxom\n1\n1\n1\n1\n1\n2 yl\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == '2\n'
    assert solve('9 4\n1\n2 a\n2 b\n1\n2 a\n2 d\n1\n2 b\n2 c\n') == '2\n'
    assert solve('18 6\n1\n2 a\n2 b\n1\n2 d\n2 c\n1\n2 d\n2 e\n1\n2 e\n2 f\n1\n2 b\n2 c\n1\n2 f\n2 a\n') == '3\n'
    assert solve('24 7\n1\n2 e\n2 f\n2 g\n2 d\n1\n2 e\n2 f\n2 g\n2 c\n1\n2 e\n2 f\n2 g\n2 b\n1\n2 a\n2 b\n1\n2 a\n2 c\n1\n2 a\n2 d\n') == '3\n'
    assert solve('21 6\n1\n2 d\n2 c\n1\n2 d\n2 e\n1\n2 a\n2 b\n1\n2 a\n2 f\n1\n2 b\n2 c\n1\n2 b\n2 f\n1\n2 f\n2 e\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
