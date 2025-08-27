import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 45\n') == '0.828427125\n'
    assert solve('6 4 30\n') == '19.668384925\n'
    assert solve('100 100 0\n') == '10000.000000000\n'
    assert solve('100 100 30\n') == '8452.994616207\n'
    assert solve('303304 904227 3\n') == '262706079399.496890000\n'
    assert solve('217708 823289 162\n') == '128074702873.298310000\n'
    assert solve('872657 1807 27\n') == '7192328.918497734\n'
    assert solve('787062 371814 73\n') == '144562337198.439790000\n'
    assert solve('925659 774524 134\n') == '587010971679.470460000\n'
    assert solve('852428 738707 49\n') == '517909750353.868960000\n'
    assert solve('991024 917226 95\n') == '843996470740.052250000\n'
    assert solve('938133 287232 156\n') == '182978083107.739690000\n'
    assert solve('76730 689942 119\n') == '6731488956.790288000\n'
    assert solve('507487 609004 180\n') == '309061612948.000000000\n'
    assert solve('646084 979010 45\n') == '491534756284.375060000\n'
    assert solve('560489 381720 91\n') == '145732354143.406560000\n'
    assert solve('991245 527535 69\n') == '298092342476.756290000\n'
    assert solve('129842 930245 115\n') == '18601787610.281502000\n'
    assert solve('44247 849307 176\n') == '25011463322.593517000\n'
    assert solve('89781 351632 35\n') == '14053275989.299274000\n'
    print('OK')

if __name__ == '__main__':
    main()
