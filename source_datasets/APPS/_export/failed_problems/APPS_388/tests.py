import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 3\nNO NO YES YES YES NO\n') == 'Ab Ac Ab Ac Af Ag Ah Ag \n'
    assert solve('9 8\nYES NO\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Ac \n'
    assert solve('3 2\nNO NO\n') == 'Ab Ab Ab \n'
    assert solve('2 2\nYES\n') == 'Ab Ac \n'
    assert solve('2 2\nNO\n') == 'Ab Ab \n'
    assert solve('7 2\nYES NO YES YES NO YES\n') == 'Ab Ac Ac Ae Af Af Ah \n'
    assert solve('18 7\nYES YES YES YES YES YES YES NO NO NO NO NO\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am An Ai Aj Ak Al Am \n'
    assert solve('50 3\nNO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO YES NO\n') == 'Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Ab Ac Bx Ac \n'
    assert solve('19 15\nNO YES YES YES NO\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am An Ao Ab Aq Ar As Af \n'
    assert solve('3 2\nNO NO\n') == 'Ab Ab Ab \n'
    assert solve('3 2\nNO YES\n') == 'Ab Ab Ad \n'
    assert solve('3 2\nYES NO\n') == 'Ab Ac Ac \n'
    assert solve('3 2\nYES YES\n') == 'Ab Ac Ad \n'
    assert solve('26 17\nNO YES YES YES NO YES NO YES YES YES\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am An Ao Ap Aq Ab As At Au Af Aw Ah Ay Az Ba \n'
    assert solve('12 2\nYES YES YES YES YES YES YES YES YES YES YES\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am \n'
    assert solve('16 2\nNO NO NO NO NO NO NO NO NO NO NO NO NO NO NO\n') == 'Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab Ab \n'
    assert solve('42 20\nYES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am An Ao Ap Aq Ar As At Au Av Aw Ax Ay Az Ba Bb Bc Bd Be Bf Bg Bh Bi Bj Bk Bl Bm Bn Bo Bp Bq \n'
    assert solve('37 14\nNO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO NO\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am An Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al Am An Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Al \n'
    assert solve('29 10\nYES NO YES NO YES NO YES YES YES YES YES NO NO NO NO NO YES YES YES YES\n') == 'Ab Ac Ad Ae Af Ag Ah Ai Aj Ak Ac Am Ae Ao Ag Aq Ar As At Au Am Ae Ao Ag Aq Ba Bb Bc Bd \n'
    assert solve('37 3\nYES NO YES NO YES NO YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES YES NO NO YES NO NO YES YES YES YES NO\n') == 'Ab Ac Ad Ac Af Ac Ah Ac Aj Ak Al Am An Ao Ap Aq Ar As At Au Av Aw Ax Ay Az Ba Bb Ba Bb Be Bb Be Bh Bi Bj Bk Bj \n'
    print('OK')

if __name__ == '__main__':
    main()
