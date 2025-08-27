import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n2 3 1000000\n4 0 4\n3 0 1000000\n4 0 1\n2 0 5\n3 1 1000000\n') == '7'
    assert solve('0 1\n242110 453990 1000000\n') == '1'
    assert solve('1 1\n500000 1 1000000\n500000 0 999999\n') == '2'
    assert solve('3 0\n3 1 1000000\n1 1 1000000\n2 1 1000000\n') == '1'
    assert solve('1 1\n999999 999999 1000000\n999999 0 999999\n') == '2'
    assert solve('0 0\n') == '1'
    assert solve('1 1\n231451 171893 1000000\n355017 0 1000000\n') == '3'
    assert solve('1 1\n83893 0 1000000\n507509 0 668083\n') == '3'
    print('OK')

if __name__ == '__main__':
    main()
