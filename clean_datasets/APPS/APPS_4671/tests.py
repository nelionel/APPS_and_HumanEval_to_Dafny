import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n07895462130\n919875641230\n9195969878') == '+91 78954 62130\n+91 91959 69878\n+91 98756 41230'
    assert solve('3\n09191919191\n9100256236\n+919593621456') == '+91 91002 56236\n+91 91919 19191\n+91 95936 21456'
    print('OK')

if __name__ == '__main__':
    main()
