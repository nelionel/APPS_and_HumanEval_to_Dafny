import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 3 4\n') == 'Impossible\n'
    assert solve('1 2 2 1\n') == '0110\n'
    assert solve('10 7 28 21\n') == '011111110000\n'
    assert solve('0 0 0 0\n') == '0\n'
    assert solve('49995000 11667 4308334 93096\n') == 'Impossible\n'
    assert solve('499928010 601314341 398636540 499991253\n') == 'Impossible\n'
    assert solve('0 2548 1752 650\n') == 'Impossible\n'
    assert solve('0 0 0 45\n') == '1111111111\n'
    assert solve('105 2 598 780\n') == '1111111111111111111111111111111111111101100000000000000\n'
    assert solve('1 0 0 0\n') == '00\n'
    assert solve('0 0 0 1\n') == '11\n'
    assert solve('0 0 1 0\n') == '10\n'
    assert solve('0 1 0 0\n') == '01\n'
    assert solve('487577 9219238 1758432 61721604\n') == 'Impossible\n'
    assert solve('1000000000 0 0 0\n') == 'Impossible\n'
    assert solve('0 1000000000 0 0\n') == 'Impossible\n'
    assert solve('0 0 1000000000 0\n') == 'Impossible\n'
    assert solve('0 0 0 1000000000\n') == 'Impossible\n'
    assert solve('0 1 1 1\n') == '101\n'
    assert solve('1 1 1 0\n') == '010\n'
    print('OK')

if __name__ == '__main__':
    main()
