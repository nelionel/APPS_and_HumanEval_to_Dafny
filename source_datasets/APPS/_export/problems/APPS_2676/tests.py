import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['4', 'a', 'abc', 'abcd', 'abcde', '5', 'aaaaa']) == ['1']
    assert solve(['4', 'a', 'aa', 'aaa', 'aaaa', '5', 'aaaaa']) == ['4']
    print('OK')

if __name__ == '__main__':
    main()
