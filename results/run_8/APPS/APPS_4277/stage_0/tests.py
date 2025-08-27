import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 9\n') == '8\n'
    assert solve('4 2 7\n') == '7\n'
    assert solve('4 2 8\n') == '8\n'
    assert solve('10 4 41\n') == '40\n'
    assert solve('2 13 33\n') == '26\n'
    assert solve('18 3 19\n') == '19\n'
    assert solve('3 9 26\n') == '26\n'
    assert solve('19 2 38\n') == '38\n'
    assert solve('5 6 30\n') == '30\n'
    assert solve('20 50 50\n') == '50\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('20 50 1\n') == '1\n'
    assert solve('20 1 50\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
