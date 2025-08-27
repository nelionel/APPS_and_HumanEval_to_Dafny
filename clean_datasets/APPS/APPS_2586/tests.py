import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 2\n3 3\n') == 'WB\nBB\nBB\nWBB\nBBB\nBBB\n'
    assert solve('16\n2 2\n2 3\n4 2\n2 5\n2 3\n3 3\n3 4\n3 5\n4 2\n3 4\n4 4\n4 5\n2 5\n3 5\n5 4\n5 5\n') == 'WB\nBB\nWBB\nBBB\nWB\nBB\nBB\nBB\nWBBBB\nBBBBB\nWBB\nBBB\nWBB\nBBB\nBBB\nWBBB\nBBBB\nBBBB\nWBBBB\nBBBBB\nBBBBB\nWB\nBB\nBB\nBB\nWBBB\nBBBB\nBBBB\nWBBB\nBBBB\nBBBB\nBBBB\nWBBBB\nBBBBB\nBBBBB\nBBBBB\nWBBBB\nBBBBB\nWBBBB\nBBBBB\nBBBBB\nWBBB\nBBBB\nBBBB\nBBBB\nBBBB\nWBBBB\nBBBBB\nBBBBB\nBBBBB\nBBBBB\n'
    print('OK')

if __name__ == '__main__':
    main()
