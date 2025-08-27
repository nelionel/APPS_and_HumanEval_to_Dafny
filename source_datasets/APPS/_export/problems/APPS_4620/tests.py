import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n6 5 1\n1 10 1\n') == '12\n11\n0\n'
    assert solve('4\n12 24 6\n52 16 4\n99 2 2\n') == '187\n167\n101\n0\n'
    assert solve('4\n12 13 1\n44 17 17\n66 4096 64\n') == '4162\n4162\n4162\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
