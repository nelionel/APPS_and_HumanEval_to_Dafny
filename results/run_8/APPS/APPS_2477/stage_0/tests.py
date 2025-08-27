import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n7 9\n') == '4\n'
    assert solve('3 0\n3 4 5\n') == '5\n'
    assert solve('10 10\n158260522 877914575 602436426 24979445 861648772 623690081 433933447 476190629 262703497 211047202\n') == '292638192\n'
    print('OK')

if __name__ == '__main__':
    main()
