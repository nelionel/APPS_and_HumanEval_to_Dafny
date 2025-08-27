import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 1\npolice\np m\n') == 'molice\n'
    assert solve('11 6\nabacabadaba\na b\nb c\na d\ne g\nf a\nb b\n') == 'cdcbcdcfcdc\n'
    assert solve('1 1\nf\nz h\n') == 'f\n'
    assert solve('1 1\na\na b\n') == 'b\n'
    assert solve('10 10\nlellelleel\ne l\ne l\ne l\ne l\ne l\ne e\nl l\nl e\nl l\ne e\n') == 'lellelleel\n'
    print('OK')

if __name__ == '__main__':
    main()
