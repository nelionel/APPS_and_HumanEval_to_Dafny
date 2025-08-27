import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2100 2500 2700 2700\n') == '2 2\n'
    assert solve('5\n1100 1900 2800 3200 3200\n') == '3 5\n'
    assert solve('20\n800 810 820 830 840 850 860 870 880 890 900 910 920 930 940 950 960 970 980 990\n') == '1 1\n'
    print('OK')

if __name__ == '__main__':
    main()
