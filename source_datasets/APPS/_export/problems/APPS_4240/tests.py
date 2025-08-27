import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('kyoto\ntokyo\n') == 'Yes\n'
    assert solve('abc\narc\n') == 'No\n'
    assert solve('aaaaaaaaaaaaaaab\naaaaaaaaaaaaaaab\n') == 'Yes\n'
    assert solve('az\nza\n') == 'Yes\n'
    assert solve('gxgpuamkx\nkszhkbpph\n') == 'No\n'
    assert solve('kinkezplvf\ninkezplvfk\n') == 'Yes\n'
    assert solve('qmopodotk\nodotkqmpo\n') == 'No\n'
    assert solve('mlvumuarenexcfycebeurgvjyospdhvuyfvtvnrdyluacvrayggwnpnzijdifyervjaoalcg\nxovldqfzaorahdigyojknviaztpcmxlvovafhjphvshyfiqqtqbxjjmqngqjhwkcexecmdkm\n') == 'No\n'
    assert solve('akbzrkjwqdyuxdvoossjoatryxmbwxbwexnagmaygzyfnzpqftobtao\nakbzrkjwqdyuxdvoossjoatryxmbwxbwexnagmaygzyfnzpqftobtao\n') == 'Yes\n'
    assert solve('ayxmwvzllkujidhukzwzcltgqngguftuahalwvjwqncksizg\nlwvjwvncksizgyaxmwqzllkuaidhukzwzcltgqngguftujha\n') == 'No\n'
    assert solve('jlkseszafzjmdtsbyldhylcgkyngvmhneqyjdugofklitxaoykfoqkzsznjyarkuprerivhubpehxmoydakklbdnfhfxamotubel\nzvbozjaraefmlotftnqrjolvuamahndekfdsqcfvmqbocbomjxrqsfskevfxphcqoqkbbomcyurwlrnhrhctntzlylvwulbdkcdp\n') == 'No\n'
    assert solve('pgykichjtpukfnlxfcevkjezqsmeycanjlbessrfazdprcomdpjimsfbuslksyveergcgmonctcsvypolplcgsqyfkilrixodiwq\nfnlxfcevkjezqsmeycanjlbessrfazdprcomdpjimsfbuslksyveergcgmonctcsvypolplcgsqyfkilrixodiwqpgykichjtpuk\n') == 'Yes\n'
    assert solve('yreiwkrpiuiasfkjexpftznqiblsrjuyfskndapwjefucdqciuehvfndghrxxnmvzljxioyundvpndabsbnwoeyomrjdcqcrxvya\napwjefucdqciuehvfndghrxxnmvzljxioyundvpyncbsbnwoeyomrjdaqcrxvyayreiwkrpiuiasfkjexpftznqiblsrjunfskdd\n') == 'No\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
