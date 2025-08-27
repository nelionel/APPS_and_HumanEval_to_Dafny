import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\n1 1 1 2 2 2 3 3 3 4 4 4 5\n') == '13'
    assert solve('5\n10 100 20 200 1\n') == '5'
    assert solve('1\n100000\n') == '1'
    assert solve('7\n3 2 1 1 4 5 1\n') == '6'
    assert solve('6\n1 1 1 2 2 2\n') == '5'
    assert solve('10\n30518 96518 74071 59971 50121 4862 43967 73607 19138 90754\n') == '10'
    assert solve('10\n4131 4373 75721 60904 4027 25878 13621 3245 60722 8295\n') == '10'
    assert solve('10\n30518 30518 30518 30518 30518 30518 30518 30518 30518 30518\n') == '10'
    assert solve('10\n63649 14562 779 31060 84730 3390 1402 70955 27426 79066\n') == '10'
    assert solve('10\n8 8 1 1 1 2 7 7 8 4\n') == '5'
    assert solve('10\n4 10 4 4 5 10 10 4 10 10\n') == '9'
    print('OK')

if __name__ == '__main__':
    main()
