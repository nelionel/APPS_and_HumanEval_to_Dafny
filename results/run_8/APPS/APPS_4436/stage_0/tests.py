import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n64\n32\n97\n2\n12345\n') == 'YES\n2 4 8 \nNO\nNO\nNO\nYES\n3 5 823 \n'
    assert solve('21\n719\n5039\n39916801\n479001599\n28657\n514229\n433494437\n66047\n263167\n16785407\n999999757\n999999761\n999999797\n999999883\n999999893\n999999929\n999999937\n991026973\n985062919\n979134757\n971230541\n') == 'NO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nNO\nYES\n983 991 997 \n'
    assert solve('1\n128\n') == 'YES\n2 4 16 \n'
    assert solve('6\n10\n10\n10\n10\n10\n10\n') == 'NO\nNO\nNO\nNO\nNO\nNO\n'
    assert solve('1\n1112\n') == 'YES\n2 4 139 \n'
    assert solve('1\n162\n') == 'YES\n2 3 27 \n'
    print('OK')

if __name__ == '__main__':
    main()
