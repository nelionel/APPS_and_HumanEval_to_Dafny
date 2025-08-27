import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('36\n') == '8\n'
    assert solve('91\n') == '3\n'
    assert solve('314159265358979323846264338327950288419716939937551058209749445923078164062862089986280348253421170\n') == '243\n'
    print('OK')

if __name__ == '__main__':
    main()
