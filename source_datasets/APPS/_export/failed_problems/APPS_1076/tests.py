import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == '5\n'
    assert solve('3 2\n') == '332748127\n'
    assert solve('14 9\n') == '969862773\n'
    assert solve('20 20\n') == '445919622\n'
    assert solve('1 2000000\n') == '2000002\n'
    assert solve('2000000 1\n') == '520971794\n'
    assert solve('2000000 2000000\n') == '507914970\n'
    assert solve('1999922 1999943\n') == '255234262\n'
    assert solve('1999968 1999941\n') == '499830706\n'
    assert solve('1999913 1999918\n') == '667185390\n'
    assert solve('1999992 1999927\n') == '334593851\n'
    assert solve('156914 1840237\n') == '51145361\n'
    assert solve('240338 1389081\n') == '827396276\n'
    assert solve('323762 937926\n') == '100358499\n'
    assert solve('1439890 486770\n') == '507402218\n'
    assert solve('7 1867300\n') == '194362425\n'
    assert solve('5 1159248\n') == '112139371\n'
    assert solve('9 708093\n') == '858055671\n'
    assert solve('1492240 6\n') == '942167012\n'
    assert solve('542960 4\n') == '215021492\n'
    print('OK')

if __name__ == '__main__':
    main()
