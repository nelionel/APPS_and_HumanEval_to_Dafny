import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '1\n'
    assert solve('3 2\n') == '1\n'
    assert solve('3 3\n') == '0\n'
    assert solve('1000000000000 1048576\n') == '118606527258\n'
    assert solve('35 4\n') == '11\n'
    assert solve('70 32\n') == '1\n'
    assert solve('79 32\n') == '1\n'
    assert solve('63 16\n') == '6\n'
    assert solve('6 4\n') == '1\n'
    assert solve('82 16\n') == '7\n'
    assert solve('4890852 16\n') == '31009\n'
    assert solve('473038165 2\n') == '406\n'
    assert solve('326051437 4\n') == '3601\n'
    assert solve('170427799 16\n') == '94897\n'
    assert solve('168544291 8\n') == '20039\n'
    assert solve('82426873 1\n') == '26\n'
    assert solve('175456797 16384\n') == '22858807\n'
    assert solve('257655784 16384\n') == '35969589\n'
    assert solve('9581849 1024\n') == '1563491\n'
    assert solve('8670529 16384\n') == '493388\n'
    print('OK')

if __name__ == '__main__':
    main()
