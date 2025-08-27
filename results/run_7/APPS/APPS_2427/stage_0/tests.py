import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n3 1 2 3 1 2 3 15\n') == '6'
    assert solve('10\n997230370 58052053 240970544 715275815 250707702 156801523 44100666 64791577 43523002 480196854\n') == '2'
    assert solve('10\n512647258 29130422 386945218 423464437 1022947864 244293674 452 216 953 822\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
