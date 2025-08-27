import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nlara@hackerrank.com\nbrian-23@hackerrank.com\nbritts_54@hackerrank.com') == "['brian-23@hackerrank.com', 'britts_54@hackerrank.com', 'lara@hackerrank.com']"
    assert solve('2\nharsh@gmail\niota_98@hackerrank.com') == "['iota_98@hackerrank.com']"
    print('OK')

if __name__ == '__main__':
    main()
