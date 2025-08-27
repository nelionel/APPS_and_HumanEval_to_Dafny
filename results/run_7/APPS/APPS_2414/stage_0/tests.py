import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 5\n314 15\n-99 99\n123 987\n') == '6\n329\n0\n1110\n'
    assert solve('1\n147 555\n') == '702\n'
    assert solve('1\n233 233\n') == '466\n'
    print('OK')

if __name__ == '__main__':
    main()
