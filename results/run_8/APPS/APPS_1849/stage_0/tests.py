import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '10\n'
    assert solve('2\n') == '180 10\n'
    assert solve('3\n') == '2610 180 10\n'
    assert solve('4\n') == '34200 2610 180 10\n'
    assert solve('5\n') == '423000 34200 2610 180 10\n'
    assert solve('6\n') == '5040000 423000 34200 2610 180 10\n'
    assert solve('7\n') == '58500000 5040000 423000 34200 2610 180 10\n'
    assert solve('8\n') == '666000000 58500000 5040000 423000 34200 2610 180 10\n'
    assert solve('9\n') == '482289529 666000000 58500000 5040000 423000 34200 2610 180 10\n'
    assert solve('10\n') == '943963054 482289529 666000000 58500000 5040000 423000 34200 2610 180 10\n'
    print('OK')

if __name__ == '__main__':
    main()
