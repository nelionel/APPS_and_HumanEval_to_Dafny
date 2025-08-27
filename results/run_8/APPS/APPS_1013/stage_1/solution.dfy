method solve(s: string) returns (result: string)
{
    var i := 0;
    var output := "";
    
    while i < |s|
    {
        if s[i] == '\n' {
            output := output + "\n";
        } else {
            output := output + [s[i]];
        }
        i := i + 1;
    }
    
    result := output;
}