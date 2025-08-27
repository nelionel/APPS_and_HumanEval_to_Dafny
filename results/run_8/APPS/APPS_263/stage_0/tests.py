import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n6\n1\n1\n1\n1\n') == '3 7\n'
    assert solve('1\n10\n5\n') == '15 15\n'
    assert solve('3\n6\n1\n6\n5\n') == '6 12\n'
    assert solve('3\n7\n1\n6\n5\n') == '7 13\n'
    assert solve('10\n1000\n100\n100\n100\n100\n100\n100\n100\n100\n100\n100\n') == '200 1100\n'
    assert solve('10\n1\n3\n3\n2\n3\n3\n3\n3\n3\n3\n3\n') == '3 4\n'
    assert solve('51\n10000\n54\n23\n93\n86\n57\n68\n42\n33\n47\n18\n78\n41\n35\n92\n32\n97\n74\n93\n27\n59\n90\n23\n79\n96\n77\n29\n88\n83\n83\n46\n94\n61\n56\n68\n43\n15\n79\n26\n36\n99\n36\n55\n77\n23\n15\n12\n84\n57\n82\n33\n14\n') == '254 10099\n'
    assert solve('100\n8000\n88\n40\n39\n88\n33\n2\n60\n93\n62\n18\n44\n53\n79\n55\n34\n71\n45\n82\n97\n96\n96\n25\n83\n83\n54\n45\n47\n59\n94\n84\n12\n33\n97\n24\n71\n28\n81\n89\n52\n87\n96\n35\n34\n31\n45\n42\n14\n74\n8\n68\n61\n36\n65\n87\n31\n18\n38\n84\n28\n74\n98\n77\n15\n85\n82\n64\n2\n93\n31\n78\n64\n35\n6\n77\n55\n70\n83\n42\n98\n38\n59\n99\n27\n66\n10\n54\n22\n94\n21\n21\n89\n86\n73\n12\n86\n1\n98\n94\n48\n51\n') == '137 8099\n'
    assert solve('10\n10\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == '2 11\n'
    assert solve('10\n10\n1\n1\n1\n2\n1\n1\n1\n1\n1\n1\n') == '3 12\n'
    assert solve('100\n1000\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == '11 1001\n'
    assert solve('1\n10000\n57\n') == '10057 10057\n'
    assert solve('1\n1000\n48\n') == '1048 1048\n'
    assert solve('2\n1000\n1\n7\n') == '504 1007\n'
    assert solve('5\n10\n68\n87\n14\n68\n23\n') == '87 97\n'
    assert solve('10\n20\n80\n41\n15\n77\n91\n82\n15\n83\n36\n3\n') == '91 111\n'
    assert solve('20\n3303\n25\n14\n77\n85\n66\n97\n9\n60\n79\n39\n47\n2\n97\n71\n45\n36\n92\n54\n62\n53\n') == '221 3400\n'
    assert solve('40\n10000\n54\n5\n23\n10\n10\n77\n15\n84\n92\n63\n34\n21\n12\n56\n25\n32\n28\n50\n50\n86\n3\n26\n39\n69\n43\n99\n71\n38\n15\n33\n50\n79\n54\n84\n33\n47\n14\n66\n99\n25\n') == '296 10099\n'
    assert solve('66\n1000\n27\n10\n63\n17\n28\n89\n34\n86\n27\n62\n26\n18\n25\n31\n45\n44\n92\n56\n47\n18\n53\n56\n79\n3\n9\n32\n88\n52\n21\n57\n97\n84\n50\n12\n6\n52\n21\n37\n24\n84\n44\n81\n41\n47\n7\n67\n93\n43\n100\n64\n82\n46\n28\n48\n1\n34\n28\n82\n15\n47\n1\n19\n34\n12\n48\n48\n') == '100 1100\n'
    assert solve('78\n9909\n63\n38\n36\n74\n56\n3\n27\n99\n71\n95\n81\n39\n45\n75\n32\n42\n5\n23\n45\n46\n63\n69\n75\n80\n89\n48\n86\n74\n18\n87\n4\n55\n54\n8\n15\n91\n39\n13\n89\n95\n75\n38\n31\n27\n48\n81\n47\n91\n62\n88\n53\n45\n73\n79\n42\n57\n72\n99\n16\n52\n15\n52\n95\n98\n26\n84\n4\n88\n31\n26\n9\n86\n29\n45\n62\n18\n99\n78\n') == '182 10008\n'
    print('OK')

if __name__ == '__main__':
    main()
