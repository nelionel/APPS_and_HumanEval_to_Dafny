import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 1 1\n1 0 1\n1 1 0\n3\n') == '7\n'
    assert solve('0 2 2\n1 0 100\n1 2 0\n3\n') == '19\n'
    assert solve('0 2 1\n1 0 100\n1 2 0\n5\n') == '87\n'
    assert solve('0 5835 1487\n6637 0 9543\n6961 6820 0\n7\n') == '723638\n'
    assert solve('0 3287 5433\n6796 0 5787\n1445 6158 0\n26\n') == '293974120391\n'
    assert solve('0 4449 3122\n6816 0 8986\n1048 1468 0\n4\n') == '73486\n'
    assert solve('0 913 8129\n8352 0 4408\n9073 7625 0\n30\n') == '6310499935698\n'
    assert solve('0 8392 3430\n5262 0 6256\n8590 8091 0\n29\n') == '3388490535940\n'
    assert solve('0 6593 2887\n9821 0 7109\n8501 917 0\n11\n') == '11231429\n'
    assert solve('0 2957 4676\n9787 0 1241\n5147 8582 0\n8\n') == '1162341\n'
    assert solve('0 4085 4623\n1929 0 2793\n902 8722 0\n11\n') == '7450335\n'
    assert solve('0 1404 2399\n3960 0 9399\n7018 4159 0\n34\n') == '79409173073874\n'
    assert solve('0 1429 1052\n4984 0 2116\n4479 782 0\n21\n') == '5047111802\n'
    assert solve('0 3844 8950\n8110 0 8591\n5977 4462 0\n7\n') == '875143\n'
    assert solve('0 7336 3824\n3177 0 6795\n4491 7351 0\n28\n') == '1538910647942\n'
    assert solve('0 8518 8166\n799 0 266\n7987 4940 0\n15\n') == '162320667\n'
    assert solve('0 2990 3624\n5985 0 9822\n3494 6400 0\n15\n') == '175936803\n'
    assert solve('0 3003 1005\n4320 0 1463\n4961 5563 0\n40\n') == '3633519425831590\n'
    assert solve('0 9916 3929\n5389 0 6509\n2557 4099 0\n38\n') == '1482783056079892\n'
    assert solve('0 2653 5614\n9654 0 8668\n6421 133 0\n40\n') == '6216516575480675\n'
    print('OK')

if __name__ == '__main__':
    main()
