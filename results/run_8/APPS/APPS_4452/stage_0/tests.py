import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5009\n7\n9876\n10000\n10\n') == '2\n9 5000 \n1\n7 \n4\n6 70 800 9000 \n1\n10000 \n1\n10 \n'
    assert solve('7\n1\n1\n1\n1\n1\n1\n1\n') == '1\n1 \n1\n1 \n1\n1 \n1\n1 \n1\n1 \n1\n1 \n1\n1 \n'
    assert solve('2\n9999\n52\n') == '4\n9 90 900 9000 \n2\n2 50 \n'
    assert solve('2\n999\n52\n') == '3\n9 90 900 \n2\n2 50 \n'
    assert solve('2\n954\n18\n') == '3\n4 50 900 \n2\n8 10 \n'
    print('OK')

if __name__ == '__main__':
    main()
