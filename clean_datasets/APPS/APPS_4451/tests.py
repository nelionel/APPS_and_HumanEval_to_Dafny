import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1 3 4 2\n') == '3 1\n1 1 1 1 1 \n'
    assert solve('6\n1 5 12 13 2 15\n') == '7 2\n2 2 1 1 2 1 \n'
    assert solve('10\n1 2 5 129 185 581 1041 1909 1580 8150\n') == '7486 3\n3 3 3 2 2 2 2 1 1 1 \n'
    assert solve('6\n1 1 2 2 3 3\n') == '2 1\n1 1 1 1 1 1 \n'
    assert solve('10\n716243820 716243820 716243820 716243820 716243820 716243820 716243820 716243820 716243820 716243820\n') == '0 1\n1 1 1 1 1 1 1 1 1 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
