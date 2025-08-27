import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n*..P*P*\n') == '3\n'
    assert solve('10\n.**PP.*P.*\n') == '2\n'
    assert solve('19\n**P.*..*..P..*.*P**\n') == '7\n'
    assert solve('12\nP**.*P*P*P**\n') == '3\n'
    assert solve('17\n.*P*P**P**.**P...\n') == '3\n'
    assert solve('58\n..P.P*.P*.P...PPP...P*....*..*.**......*P.*P.....**P...*P*\n') == '9\n'
    assert solve('10\n..P*.P.*.*\n') == '4\n'
    assert solve('10\n***.*.*..P\n') == '9\n'
    assert solve('15\nP***..PPP..P*.P\n') == '3\n'
    assert solve('15\n*.*....*P......\n') == '8\n'
    assert solve('20\n.P**P**P**PP.PP**PP*\n') == '2\n'
    assert solve('20\n.....*.**..........P\n') == '14\n'
    assert solve('25\nP*P*P.**.PPPP.*.P.*..P...\n') == '2\n'
    assert solve('25\n...*..**..*.....*..*...P.\n') == '20\n'
    assert solve('30\n*P.*...*.**..P**...***.*...**.\n') == '15\n'
    assert solve('30\n.*...*.......................P\n') == '28\n'
    assert solve('35\n..PP.P....*PP.*.PPPP.*P.P.PPPP.*.P.\n') == '2\n'
    assert solve('35\n....*..*.*.*.....*.*..P*...*...*...\n') == '36\n'
    assert solve('40\n...**P*P*...P.*PP***.*..P..**.**PP**.*.*\n') == '6\n'
    assert solve('40\nP*....*.*....*...*..*.......*...**..***.\n') == '38\n'
    print('OK')

if __name__ == '__main__':
    main()
