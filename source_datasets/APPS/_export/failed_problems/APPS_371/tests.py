import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '8\n'
    assert solve('8\n') == '54\n'
    assert solve('10\n') == '-1\n'
    assert solve('27\n') == '152\n'
    assert solve('28206\n') == '139840\n'
    assert solve('32\n') == '184\n'
    assert solve('115\n') == '608\n'
    assert solve('81258\n') == '402496\n'
    assert solve('116003\n') == '574506\n'
    assert solve('149344197\n') == '739123875\n'
    assert solve('57857854\n') == '286347520\n'
    assert solve('999999999999999\n') == '-1\n'
    assert solve('181023403153\n') == '895903132760\n'
    assert solve('196071196742\n') == '970376182648\n'
    assert solve('49729446417673\n') == '246116048009288\n'
    assert solve('14821870173923\n') == '73354931125416\n'
    assert solve('29031595887308\n') == '143680297402952\n'
    assert solve('195980601490039\n') == '969927770453672\n'
    assert solve('181076658641313\n') == '896166653569800\n'
    assert solve('166173583620704\n') == '822409831653228\n'
    print('OK')

if __name__ == '__main__':
    main()
