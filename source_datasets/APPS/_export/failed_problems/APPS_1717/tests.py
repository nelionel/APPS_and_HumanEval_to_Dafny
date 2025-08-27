import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '7\n'
    assert solve('10\n') == '39916801\n'
    assert solve('2\n') == '3\n'
    assert solve('20\n') == '232792561\n'
    assert solve('21\n') == '232792561\n'
    assert solve('23\n') == '5354228881\n'
    assert solve('24\n') == '5354228881\n'
    assert solve('28\n') == '80313433201\n'
    assert solve('29\n') == '2329089562801\n'
    assert solve('30\n') == '2329089562801\n'
    assert solve('4\n') == '13\n'
    assert solve('5\n') == '61\n'
    assert solve('7\n') == '421\n'
    assert solve('8\n') == '841\n'
    assert solve('9\n') == '2521\n'
    assert solve('13\n') == '360361\n'
    assert solve('14\n') == '360361\n'
    assert solve('19\n') == '232792561\n'
    print('OK')

if __name__ == '__main__':
    main()
