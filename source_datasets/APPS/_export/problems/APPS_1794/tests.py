import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4 4 4\n') == '6\n'
    assert solve('5\n2 3 5 5\n') == '17\n'
    assert solve('2\n2\n') == '1\n'
    assert solve('10\n2 10 8 7 8 8 10 9 10\n') == '63\n'
    assert solve('3\n3 3\n') == '3\n'
    assert solve('4\n3 3 4\n') == '8\n'
    assert solve('5\n4 4 4 5\n') == '13\n'
    assert solve('6\n3 3 6 6 6\n') == '21\n'
    assert solve('7\n7 3 4 6 6 7\n') == '35\n'
    assert solve('8\n3 7 7 8 8 7 8\n') == '37\n'
    assert solve('9\n2 9 7 6 9 7 8 9\n') == '52\n'
    print('OK')

if __name__ == '__main__':
    main()
