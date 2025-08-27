method solve(w: int, h: int, k: int) returns (result: int)
{
    var ans := 0;
    var curr_w := w;
    var curr_h := h;
    var i := 0;
    
    while i < k {
        ans := ans + curr_w * 2 + (curr_h - 2) * 2;
        curr_w := curr_w - 4;
        curr_h := curr_h - 4;
        i := i + 1;
    }
    
    return ans;
}