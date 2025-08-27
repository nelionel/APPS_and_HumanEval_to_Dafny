import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '6.28318530717958623200\n'
    assert solve('73\n') == '458.67252742410977361942\n'
    assert solve('2\n') == '12.56637061435917246399\n'
    assert solve('3\n') == '18.84955592153875869599\n'
    assert solve('4\n') == '25.13274122871834492798\n'
    assert solve('13\n') == '81.68140899333462812137\n'
    assert solve('20\n') == '125.66370614359172463992\n'
    assert solve('38\n') == '238.76104167282426260499\n'
    assert solve('41\n') == '257.61059759436301419555\n'
    assert solve('84\n') == '527.78756580308527190937\n'
    assert solve('99\n') == '622.03534541077908670559\n'
    assert solve('100\n') == '628.31853071795865162130\n'
    print('OK')

if __name__ == '__main__':
    main()
