import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3 1\n8\n5\n111\n17\n') == '0\n'
    assert solve('3 3 3\n1\n2\n3\n4\n') == '3\n'
    assert solve('4 2 2\n5\n6\n7\n') == '2\n'
    assert solve('4 7 4\n9\n10\n5\n12\n4\n12\n7\n10\n') == '7\n'
    assert solve('2 7 2\n1\n1\n1\n1\n1\n1\n1\n1\n') == '7\n'
    assert solve('6 8 2\n46\n59\n38\n5\n13\n54\n26\n62\n18\n') == '2\n'
    assert solve('5 6 3\n16\n9\n24\n5\n17\n27\n20\n') == '4\n'
    assert solve('7 9 1\n27\n7\n12\n29\n51\n67\n9\n112\n62\n68\n') == '0\n'
    assert solve('9 20 2\n197\n45\n217\n9\n156\n335\n21\n90\n33\n292\n151\n153\n289\n483\n362\n509\n234\n115\n343\n341\n50\n') == '1\n'
    assert solve('13 27 7\n1893\n370\n7320\n5753\n4418\n2146\n2702\n5013\n5959\n1929\n7611\n7013\n540\n3454\n4271\n2887\n4724\n3520\n2111\n5845\n1868\n7659\n3040\n3775\n6507\n4917\n7506\n2515\n') == '20\n'
    assert solve('1 1 1\n1\n1\n') == '1\n'
    assert solve('20 1 1\n1000\n2\n') == '0\n'
    assert solve('3 3 3\n3\n3\n3\n7\n') == '3\n'
    assert solve('2 2 1\n2\n1\n1\n') == '1\n'
    assert solve('3 3 2\n7\n7\n6\n2\n') == '3\n'
    assert solve('20 1 1\n9999\n9997\n') == '1\n'
    assert solve('5 4 1\n1\n2\n4\n8\n16\n') == '0\n'
    assert solve('5 2 2\n9\n7\n10\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
