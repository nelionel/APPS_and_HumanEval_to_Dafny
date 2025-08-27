import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\na aa aaa ab abb\n') == '2'
    assert solve('3\namer arem mrea\n') == '1'
    assert solve('10\nbda bbb cda dca dda dcb bcd dcb ada ddd\n') == '6'
    assert solve('2\nfhjlqs aceginpr\n') == '2'
    assert solve('2\nbcdfghimn efghijlmo\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
