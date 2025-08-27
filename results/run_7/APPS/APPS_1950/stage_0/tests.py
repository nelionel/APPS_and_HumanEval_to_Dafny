import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '6\n'
    assert solve('4\n2 3 4 5\n') == '19\n'
    assert solve('6\n1 4 4 4 4 4\n') == '38\n'
    assert solve('8\n821407370 380061316 428719552 90851747 825473738 704702117 845629927 245820158\n') == '8176373828\n'
    assert solve('1\n10\n') == '0\n'
    assert solve('1\n4\n') == '0\n'
    assert solve('1\n12312\n') == '0\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('2\n3 4\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
