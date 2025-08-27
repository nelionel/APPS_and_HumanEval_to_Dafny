import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 3 4\n1 3 6\n') == '60\n'
    assert solve('6 5\n-790013317 -192321079 95834122 418379342 586260100 802780784\n-253230108 193944314 363756450 712662868 735867677\n') == '835067060\n'
    print('OK')

if __name__ == '__main__':
    main()
