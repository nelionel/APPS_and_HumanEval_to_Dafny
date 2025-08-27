import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('500 1000 20 30\n') == 'Vasya\n'
    assert solve('1000 1000 1 1\n') == 'Tie\n'
    assert solve('1500 1000 176 177\n') == 'Misha\n'
    assert solve('1500 1000 74 177\n') == 'Misha\n'
    assert solve('750 2500 175 178\n') == 'Vasya\n'
    assert solve('750 1000 54 103\n') == 'Tie\n'
    assert solve('2000 1250 176 130\n') == 'Tie\n'
    assert solve('1250 1750 145 179\n') == 'Tie\n'
    assert solve('2000 2000 176 179\n') == 'Tie\n'
    assert solve('1500 1500 148 148\n') == 'Tie\n'
    assert solve('2750 1750 134 147\n') == 'Misha\n'
    assert solve('3250 250 175 173\n') == 'Misha\n'
    assert solve('500 500 170 176\n') == 'Misha\n'
    assert solve('250 1000 179 178\n') == 'Vasya\n'
    assert solve('3250 1000 160 138\n') == 'Misha\n'
    assert solve('3000 2000 162 118\n') == 'Tie\n'
    assert solve('1500 1250 180 160\n') == 'Tie\n'
    assert solve('1250 2500 100 176\n') == 'Tie\n'
    assert solve('3500 3500 177 178\n') == 'Tie\n'
    assert solve('3000 3250 16 34\n') == 'Tie\n'
    print('OK')

if __name__ == '__main__':
    main()
