import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4 4\n1000000000 0\n7 15\n8 7\n') == '2\n0\n7\n5\n'
    assert solve('2\n7 4\n1 5\n') == '3\n1\n'
    assert solve('1\n33993 5\n') == '5\n'
    assert solve('1\n666 666\n') == '444\n'
    assert solve('1\n667 666\n') == '444\n'
    assert solve('1\n656 656\n') == '437\n'
    assert solve('1\n1656 5\n') == '5\n'
    assert solve('1\n1319 1777\n') == '1032\n'
    print('OK')

if __name__ == '__main__':
    main()
