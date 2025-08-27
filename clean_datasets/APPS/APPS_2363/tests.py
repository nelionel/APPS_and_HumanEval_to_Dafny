import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n4 17\n7 987654321\n') == '8\n141093479\n'
    assert solve('10\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n7 987654321\n') == '141093479\n141093479\n141093479\n141093479\n141093479\n141093479\n141093479\n141093479\n141093479\n141093479\n'
    assert solve('1\n536870912 32\n') == '16777216\n'
    assert solve('3\n1000000000 1\n1000000000 1\n1 100000000\n') == '1000000000\n1000000000\n100000000\n'
    print('OK')

if __name__ == '__main__':
    main()
