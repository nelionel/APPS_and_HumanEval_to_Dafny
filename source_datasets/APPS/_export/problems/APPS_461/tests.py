import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2\n3\n1\n') == '3\n'
    assert solve('1\n2\n3\n5\n') == '0\n'
    assert solve('10\n1\n8\n3\n') == '9\n'
    assert solve('7\n10\n5\n6\n') == '30\n'
    assert solve('9\n9\n7\n5\n') == '42\n'
    assert solve('9\n37\n85\n76\n') == '296\n'
    assert solve('76\n46\n77\n11\n') == '860\n'
    assert solve('80\n42\n1\n37\n') == '79\n'
    assert solve('8\n80\n55\n1\n') == '61\n'
    assert solve('10\n13\n72\n17\n') == '117\n'
    assert solve('9\n24\n1\n63\n') == '8\n'
    assert solve('65\n5\n8\n7\n') == '320\n'
    assert solve('56\n8\n9\n3\n') == '170\n'
    assert solve('59\n8\n1\n2\n') == '58\n'
    assert solve('75\n50\n50\n5\n') == '415\n'
    assert solve('75\n54\n76\n66\n') == '3996\n'
    assert solve('73\n71\n69\n66\n') == '4755\n'
    assert solve('83\n58\n88\n16\n') == '1354\n'
    assert solve('74\n31\n11\n79\n') == '803\n'
    assert solve('62\n27\n16\n72\n') == '976\n'
    print('OK')

if __name__ == '__main__':
    main()
