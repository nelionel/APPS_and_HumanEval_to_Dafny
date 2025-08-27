import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5\n6\n3\n1\n2\n') == '6\n'
    assert solve('12\n11\n13\n20\n4\n6\n') == '102\n'
    assert solve('17\n14\n5\n21\n15\n17\n') == '325\n'
    assert solve('43475\n48103\n50473\n97918\n991\n974\n') == '89936047\n'
    assert solve('35361\n35182\n68078\n30077\n870\n907\n') == '27279839\n'
    assert solve('84205\n15736\n30259\n79331\n647\n378\n') == '51327157\n'
    assert solve('220\n623\n94\n463\n28\n656\n') == '67824\n'
    assert solve('100000\n100000\n100000\n100000\n1000\n1\n') == '100000000\n'
    assert solve('22606\n4759\n37264\n19105\n787\n237\n') == '15035635\n'
    assert solve('630\n312\n279\n823\n316\n915\n') == '427189\n'
    assert solve('86516\n30436\n14408\n80824\n605\n220\n') == '48898520\n'
    assert solve('1\n1\n1\n2\n100\n200\n') == '300\n'
    assert solve('406\n847\n512\n65\n86\n990\n') == '64350\n'
    assert solve('250\n400\n766\n246\n863\n166\n') == '212298\n'
    assert solve('724\n20\n391\n850\n639\n149\n') == '465616\n'
    assert solve('30233\n27784\n36393\n81065\n782\n953\n') == '50120358\n'
    assert solve('61455\n43924\n94322\n83903\n855\n232\n') == '57751961\n'
    assert solve('68576\n46084\n31772\n10708\n632\n408\n') == '6767456\n'
    assert solve('19969\n99297\n44283\n67490\n71\n20\n') == '2303459\n'
    assert solve('68814\n96071\n14437\n59848\n848\n195\n') == '50751104\n'
    print('OK')

if __name__ == '__main__':
    main()
