import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1\n5\n499993\n') == '0\n40\n41664916690999888\n'
    assert solve('1\n499999\n') == '41666416667000000\n'
    assert solve('1\n69791\n') == '113312287936960\n'
    assert solve('3\n5\n3005\n3005\n') == '40\n9045074040\n9045074040\n'
    assert solve('1\n214541\n') == '3291619655775960\n'
    assert solve('1\n214145\n') == '3273426253628160\n'
    print('OK')

if __name__ == '__main__':
    main()
