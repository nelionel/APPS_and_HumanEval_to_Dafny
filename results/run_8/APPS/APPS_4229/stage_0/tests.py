import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('15\n') == '60\n'
    assert solve('1000000\n') == '266666333332\n'
    assert solve('999997\n') == '266665333334\n'
    assert solve('1\n') == '1\n'
    assert solve('445802\n') == '52997595603\n'
    assert solve('870108\n') == '201890463153\n'
    assert solve('384124\n') == '39347332207\n'
    assert solve('159410\n') == '6776465962\n'
    assert solve('604236\n') == '97360184137\n'
    assert solve('65843\n') == '1156128457\n'
    assert solve('39174\n') == '409235107\n'
    assert solve('307121\n') == '25152923253\n'
    assert solve('167442\n') == '7476419253\n'
    assert solve('212443\n') == '12035221696\n'
    assert solve('420839\n') == '47228348160\n'
    print('OK')

if __name__ == '__main__':
    main()
