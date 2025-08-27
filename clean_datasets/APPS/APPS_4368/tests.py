import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 2\n') == '4\n'
    assert solve('1010101 10\n') == '7\n'
    assert solve('314159265 3\n') == '18\n'
    assert solve('1000000000 2\n') == '30\n'
    assert solve('1 2\n') == '1\n'
    assert solve('282475249 7\n') == '11\n'
    assert solve('282475248 7\n') == '10\n'
    assert solve('282475250 7\n') == '11\n'
    assert solve('25863031 5\n') == '11\n'
    assert solve('801037529 8\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
