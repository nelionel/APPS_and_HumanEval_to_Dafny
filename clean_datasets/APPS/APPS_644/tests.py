import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\nadd\nfor 43\nend\nfor 10\nfor 15\nadd\nend\nadd\nend\n') == '161\n'
    assert solve('2\nfor 62\nend\n') == '0\n'
    assert solve('11\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nadd\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('1\nadd\n') == '1\n'
    assert solve('65\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nfor 2\nadd\nadd\nadd\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('31\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nfor 5\nadd\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('13\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 1\nend\nadd\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('7\nfor 2\nfor 3\nfor 1\nend\nadd\nend\nend\n') == '6\n'
    assert solve('21\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nadd\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('13\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 2\nend\nadd\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('23\nfor 64\nfor 64\nfor 64\nfor 64\nfor 64\nfor 64\nfor 64\nfor 64\nfor 64\nfor 64\nfor 8\nadd\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('36\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nfor 16\nadd\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nfor 4\nadd\nend\n') == 'OVERFLOW!!!\n'
    assert solve('49\nfor 68\nadd\nend\nfor 82\nadd\nend\nfor 90\nend\nfor 76\nend\nadd\nadd\nadd\nfor 52\nadd\nfor 15\nadd\nend\nadd\nfor 83\nadd\nfor 74\nend\nfor 35\nend\nfor 98\nend\nadd\nadd\nfor 62\nadd\nadd\nadd\nend\nend\nadd\nfor 26\nend\nfor 18\nadd\nfor 30\nfor 60\nend\nadd\nfor 52\nend\nend\nend\nend\n') == '845829\n'
    assert solve('13\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 1\nadd\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('38\nfor 54\nadd\nadd\nfor 66\nend\nend\nfor 60\nend\nfor 10\nfor 56\nend\nadd\nadd\nadd\nend\nadd\nfor 11\nadd\nfor 60\nadd\nadd\nfor 1\nadd\nend\nfor 81\nfor 74\nfor 60\nfor 14\nadd\nfor 33\nend\nadd\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('37\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nend\nend\nadd\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\nend\n') == 'OVERFLOW!!!\n'
    assert solve('12\nfor 2\nadd\nfor 2\nadd\nend\nfor 2\nadd\nend\nfor 2\nadd\nend\nend\n') == '14\n'
    assert solve('38\nfor 56\nend\nadd\nadd\nfor 66\nadd\nfor 99\nfor 6\nfor 89\nfor 29\nfor 94\nend\nfor 31\nadd\nend\nadd\nend\nadd\nadd\nend\nend\nadd\nend\nadd\nfor 80\nend\nfor 81\nfor 41\nfor 1\nend\nadd\nend\nadd\nend\nadd\nfor 22\nend\nend\n') == '3245146346\n'
    assert solve('15\nfor 10\nadd\nadd\nfor 20\nadd\nend\nadd\nfor 10\nadd\nend\nadd\nfor 10\nadd\nend\nend\n') == '440\n'
    assert solve('11\nfor 100\nfor 100\nfor 100\nfor 100\nfor 100\nend\nend\nend\nend\nadd\nend\n') == '100\n'
    print('OK')

if __name__ == '__main__':
    main()
