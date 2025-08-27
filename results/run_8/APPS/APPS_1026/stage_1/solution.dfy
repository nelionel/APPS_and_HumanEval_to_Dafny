method solve() returns (result: int)
{
    var keys := [1, 2, 3]; // example keys
    var pp := map[1 := 10, 2 := 20, 3 := 30]; // example map
    result := 0;
    
    var i := 0;
    while i < |keys| {
        var key := keys[i];
        if key in pp {
            result := pp[key];
        }
        i := i + 1;
    }
}