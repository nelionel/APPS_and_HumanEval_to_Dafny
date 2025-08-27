import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 5 2\n') == '53\n'
    assert solve('9 9 9\n') == '108\n'
    assert solve('6 6 7\n') == '82\n'
    assert solve('9 2 8\n') == '100\n'
    assert solve('6 4 7\n') == '80\n'
    assert solve('7 9 7\n') == '104\n'
    assert solve('4 7 4\n') == '78\n'
    assert solve('6 3 4\n') == '67\n'
    assert solve('4 3 2\n') == '45\n'
    assert solve('9 9 4\n') == '103\n'
    print('OK')

if __name__ == '__main__':
    main()
