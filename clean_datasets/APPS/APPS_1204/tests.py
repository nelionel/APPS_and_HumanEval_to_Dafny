import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 1\n1 4\n2 2\n') == '3\n'
    assert solve('2 1\n3 2\n4 0\n') == '-1\n'
    assert solve('5 2\n2 10\n2 10\n1 1\n3 1\n3 1\n') == '12\n'
    assert solve('1 1\n1 200000\n') == '200000\n'
    assert solve('1 2\n1 100000\n') == '0\n'
    assert solve('1 1\n200000 0\n') == '-1\n'
    assert solve('9 4\n3 10\n4 11\n4 2\n1 3\n1 7\n2 5\n2 6\n3 4\n1 7\n') == '14\n'
    assert solve('3 3\n4 154461\n7 14431\n3 186162\n') == '355054\n'
    assert solve('6 4\n1 159371\n1 73897\n1 181693\n4 187816\n3 154227\n1 188146\n') == '387495\n'
    assert solve('10 2\n0 52\n4 37\n7 73\n1 79\n1 39\n0 24\n4 74\n9 34\n4 18\n7 41\n') == '266\n'
    assert solve('15 1\n0 4\n0 7\n0 9\n0 0\n1 0\n1 2\n1 9\n2 2\n0 0\n1 6\n0 4\n2 1\n0 4\n1 3\n2 8\n') == '1\n'
    assert solve('15 1\n3 1\n1 7\n1 2\n0 8\n1 3\n3 2\n0 10\n2 2\n2 6\n0 3\n2 3\n2 0\n3 10\n0 4\n3 6\n') == '7\n'
    assert solve('15 2\n7 42\n6 25\n7 63\n0 37\n0 27\n8 47\n4 65\n3 48\n10 22\n1 9\n5 1\n5 96\n0 42\n3 5\n9 4\n') == '177\n'
    assert solve('15 5\n10 92\n0 42\n0 21\n2 84\n8 83\n4 87\n4 63\n4 96\n5 14\n1 38\n2 68\n2 17\n10 13\n8 56\n8 92\n') == '264\n'
    assert solve('15 15\n4 69\n1 17\n8 28\n0 81\n7 16\n4 50\n1 36\n6 7\n5 60\n2 28\n1 83\n7 49\n8 30\n6 4\n6 35\n') == '11\n'
    assert solve('15 12\n2 77\n8 79\n5 70\n0 1\n0 4\n6 10\n4 38\n3 36\n9 1\n2 9\n0 72\n10 17\n5 93\n7 10\n3 49\n') == '10\n'
    assert solve('15 1\n5 12184\n4 79635\n5 18692\n5 125022\n5 157267\n2 15621\n0 126533\n0 9106\n1 116818\n3 65819\n4 89314\n5 102884\n1 174638\n2 191411\n4 103238\n') == '290371\n'
    assert solve('15 1\n8 79548\n2 109344\n1 40450\n5 65400\n10 93553\n10 83467\n4 122907\n6 55664\n5 111819\n2 56263\n10 188767\n6 15848\n10 110978\n3 137786\n10 199546\n') == '909936\n'
    assert solve('15 8\n5 167779\n4 185771\n13 68521\n14 9404\n6 58046\n0 173221\n13 171983\n1 54178\n13 179027\n0 80028\n13 77065\n8 181620\n7 138547\n11 174685\n6 74881\n') == '480642\n'
    assert solve('15 7\n5 189560\n2 161786\n6 30931\n9 66796\n3 101468\n3 140646\n3 30237\n6 90950\n10 67214\n0 32922\n4 98246\n11 161468\n9 6144\n13 275\n9 7847\n') == '199306\n'
    print('OK')

if __name__ == '__main__':
    main()
