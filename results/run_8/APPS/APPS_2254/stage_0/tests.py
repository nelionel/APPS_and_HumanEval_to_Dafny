import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n6 7 14\n') == '2\n'
    assert solve('4\n1 2 1 16\n') == '4\n'
    assert solve('1\n4\n') == '0\n'
    assert solve('1\n15\n') == '0\n'
    assert solve('5\n1000000000000000000 352839520853234088 175235832528365792 753467583475385837 895062156280564685\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
