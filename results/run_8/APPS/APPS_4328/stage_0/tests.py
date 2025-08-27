import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 12\n') == '16\n'
    assert solve('8 20\n') == '12\n'
    assert solve('1 1\n') == '2\n'
    assert solve('2 6\n') == '8\n'
    assert solve('6 12\n') == '18\n'
    assert solve('1 12\n') == '13\n'
    assert solve('7 9\n') == '2\n'
    assert solve('1 19\n') == '20\n'
    assert solve('1 20\n') == '21\n'
    assert solve('20 20\n') == '40\n'
    assert solve('19 20\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
