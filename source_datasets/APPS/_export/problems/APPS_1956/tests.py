import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5 8\n1 4\n3 10\n') == '1 1\n'
    assert solve('4\n1 2\n2 3\n3 4\n4 5\n') == '0 0\n'
    assert solve('1\n1 1\n') == '0 1\n'
    assert solve('2\n1 9\n4 5\n') == '0 0\n'
    assert solve('2\n1 2\n2 8\n') == '1 0\n'
    assert solve('6\n216986951114298167 235031205335543871\n148302405431848579 455670351549314242\n506251128322958430 575521452907339082\n1 768614336404564650\n189336074809158272 622104412002885672\n588320087414024192 662540324268197150\n') == '1 0\n'
    assert solve('20\n1 12\n5 24\n12 15\n15 21\n7 18\n5 7\n8 13\n13 19\n16 19\n15 25\n1 22\n20 24\n2 9\n2 11\n3 23\n10 17\n14 17\n15 19\n5 18\n17 25\n') == '0 0\n'
    assert solve('13\n8 10\n8 32\n8 10\n8 32\n31 34\n8 8\n1 34\n8 24\n26 34\n18 31\n1 8\n1 8\n2 7\n') == '1 1\n'
    assert solve('3\n34 34\n2 8\n34 36\n') == '0 1\n'
    print('OK')

if __name__ == '__main__':
    main()
