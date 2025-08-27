import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n10\nG\n') == '30\n'
    assert solve('2\n10 10\nWL\n') == '40\n'
    assert solve('2\n1 2\nWL\n') == '8\n'
    assert solve('3\n10 10 10\nGLW\n') == '80\n'
    assert solve('2\n2 10\nGL\n') == '60\n'
    assert solve('1\n10\nW\n') == '20\n'
    assert solve('1\n9\nW\n') == '18\n'
    assert solve('1\n9\nG\n') == '27\n'
    assert solve('2\n10 10\nGL\n') == '60\n'
    assert solve('3\n10 10 50\nWGL\n') == '220\n'
    assert solve('3\n10 9 10\nGLW\n') == '77\n'
    assert solve('2\n100 100\nWG\n') == '400\n'
    assert solve('2\n100 100\nGW\n') == '500\n'
    assert solve('2\n1 1000000000000\nGW\n') == '2000000000003\n'
    assert solve('4\n1 1 1 1\nWGWL\n') == '8\n'
    assert solve('10\n324839129156 133475576222 987711341463 185514358673 88712073883 243757012712 950854402304 21947060440 598567289966 674328002732\nGLLLLLLLLW\n') == '20611890699442\n'
    assert solve('5\n2 2 1 1 1\nWGLLW\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
