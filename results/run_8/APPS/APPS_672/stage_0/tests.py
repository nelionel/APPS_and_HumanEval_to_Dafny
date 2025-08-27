import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('21 5\n') == '2\n'
    assert solve('9435152 272\n') == '282\n'
    assert solve('10 10\n') == 'infinity\n'
    assert solve('0 1000000000\n') == '0\n'
    assert solve('11 2\n') == '2\n'
    assert solve('1 0\n') == '1\n'
    assert solve('0 0\n') == 'infinity\n'
    assert solve('121 0\n') == '3\n'
    assert solve('772930485 686893955\n') == '0\n'
    assert solve('257424 24\n') == '127\n'
    assert solve('295138437 589952171\n') == '0\n'
    assert solve('223093836 966\n') == '399\n'
    assert solve('233758336 10665466\n') == '13\n'
    assert solve('223092887 17\n') == '500\n'
    assert solve('223094728 1858\n') == '371\n'
    assert solve('223092899 29\n') == '495\n'
    assert solve('997920 0\n') == '240\n'
    assert solve('887043 3\n') == '213\n'
    assert solve('124 24\n') == '3\n'
    assert solve('982901 101\n') == '193\n'
    print('OK')

if __name__ == '__main__':
    main()
