import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n73452\n') == 'YES\n'
    assert solve('4\n1248\n') == 'NO\n'
    assert solve('2\n00\n') == 'YES\n'
    assert solve('3\n555\n') == 'YES\n'
    assert solve('8\n00020200\n') == 'YES\n'
    assert solve('4\n7435\n') == 'NO\n'
    assert solve('99\n999999999999999999999999999999999999999999999918888888888888888888888888888888888888888888888888887\n') == 'YES\n'
    assert solve('5\n11980\n') == 'NO\n'
    assert solve('4\n2680\n') == 'YES\n'
    assert solve('15\n333703919182090\n') == 'YES\n'
    assert solve('8\n54174760\n') == 'YES\n'
    assert solve('84\n123608423980567916563149282633127550576921328162851174479585123236498689270768303090\n') == 'YES\n'
    assert solve('11\n24954512677\n') == 'NO\n'
    assert solve('89\n48529517761848681629105032446942740017666077684799424820853864981046129532307202343543879\n') == 'NO\n'
    assert solve('14\n34732091671571\n') == 'YES\n'
    assert solve('5\n30213\n') == 'YES\n'
    assert solve('7\n0010120\n') == 'YES\n'
    assert solve('75\n701550968134602984948768446130093645674414572984517902437769409395298622678\n') == 'NO\n'
    assert solve('10\n7232095599\n') == 'NO\n'
    assert solve('7\n5541514\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
