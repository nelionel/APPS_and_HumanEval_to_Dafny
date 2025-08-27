import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n*G*S\nG**S\n*G*S\n') == '2\n'
    assert solve('1 3\nS*G\n') == '-1\n'
    assert solve('10 10\nG********S\n*G*******S\n**G******S\n***G*****S\n****G****S\n*****G***S\n******G**S\n*******G*S\n********GS\nG********S\n') == '9\n'
    assert solve('5 10\nG***S*****\nG****S****\n***GS*****\nG*S*******\nG***S*****\n') == '4\n'
    assert solve('4 8\nG*S*****\n****G*S*\nG*****S*\n**G***S*\n') == '3\n'
    assert solve('4 10\n***G****S*\n*****GS***\nG****S****\nG*******S*\n') == '3\n'
    assert solve('1 2\nSG\n') == '-1\n'
    assert solve('1 2\nGS\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
