import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n10\n8\n8\n6\n') == '3\n'
    assert solve('3\n15\n15\n15\n') == '1\n'
    assert solve('7\n50\n30\n50\n100\n50\n80\n30\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
