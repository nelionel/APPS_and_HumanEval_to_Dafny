import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n*.*\n.*.\n*.*\n') == '3.3\n.5.\n3.3\n'
    assert solve('4 5\n**..*\n..***\n.*.*.\n*.*.*\n') == '46..3\n..732\n.6.4.\n5.4.3\n'
    assert solve('1 1\n*\n') == '1\n'
    assert solve('1 1\n.\n') == '.\n'
    assert solve('1 10\n**********\n') == '1111111111\n'
    assert solve('1 10\n*.***.**.*\n') == '2.212.22.2\n'
    assert solve('10 1\n*\n*\n*\n*\n*\n.\n*\n.\n*\n*\n') == '1\n1\n1\n1\n2\n.\n3\n.\n2\n1\n'
    assert solve('10 1\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n') == '.\n.\n.\n.\n.\n.\n.\n.\n.\n.\n'
    assert solve('10 10\n*.*...*.**\n..*...*.**\n.**.***...\n....*.*.**\n***....***\n.*..*...*.\n.***.*..*.\n.*****.*.*\n*.***.*...\n..*..*....\n') == '9.9...5.71\n..9...5.77\n.99.997...\n....9.5.77\n299....513\n.2..0...1.\n.490.0..9.\n.71120.7.1\n7.434.8...\n..6..2....\n'
    print('OK')

if __name__ == '__main__':
    main()
