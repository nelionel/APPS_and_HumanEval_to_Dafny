import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('101\n') == '4\n'
    assert solve('2\n') == '-1\n'
    assert solve('999983\n') == '999982\n'
    assert solve('1\n') == '1\n'
    assert solve('1000000\n') == '-1\n'
    assert solve('11\n') == '2\n'
    assert solve('13\n') == '6\n'
    assert solve('999863\n') == '999862\n'
    assert solve('999953\n') == '999952\n'
    assert solve('237169\n') == '486\n'
    assert solve('3\n') == '3\n'
    assert solve('531441\n') == '531441\n'
    assert solve('7\n') == '1\n'
    assert solve('823543\n') == '100842\n'
    assert solve('21\n') == '3\n'
    assert solve('823543\n') == '100842\n'
    assert solve('871131\n') == '5040\n'
    assert solve('260522\n') == '-1\n'
    assert solve('436426\n') == '-1\n'
    assert solve('979445\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
