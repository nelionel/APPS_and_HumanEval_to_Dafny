method solve(input: string) returns (result: string)
{
    // Parse input
    var lines := SplitLines(input);
    if |lines| < 2 {
        result := "-1\n";
        return;
    }

    var n := ParseInt(lines[0]);
    if n <= 0 {
        result := "-1\n";
        return;
    }

    var values := ParseInts(lines[1]);
    if |values| != n {
        result := "-1\n";
        return;
    }

    var a := values;

    // First pass: check if we can partition into valid days
    var inOffice := {};
    var valid := true;
    var dayCounts := [];
    var currentCount := 0;
    var i := 0;

    while i < |a| && valid
    {
        currentCount := currentCount + 1;
        var event := a[i];

        if event > 0 {
            inOffice := inOffice + {event};
        } else {
            var employee := -event;
            if employee !in inOffice {
                valid := false;
            } else {
                inOffice := inOffice - {employee};
            }
        }

        if inOffice == {} {
            dayCounts := dayCounts + [currentCount];
            currentCount := 0;
        }

        i := i + 1;
    }

    // If there are still people in office at the end, invalid
    if currentCount > 0 {
        valid := false;
    }

    // Second pass: check for duplicate entries within same day
    if valid {
        var startIdx := 0;
        var dayIdx := 0;

        while dayIdx < |dayCounts| && valid {
            var dayLength := dayCounts[dayIdx];
            var employeeCount := map[];
            var j := 0;

            while j < dayLength {
                var event := a[startIdx + j];
                var employee := if event >= 0 then event else -event;

                if employee in employeeCount {
                    employeeCount := employeeCount[employee := employeeCount[employee] + 1];
                } else {
                    employeeCount := employeeCount[employee := 1];
                }
                j := j + 1;
            }

            // Check if any employee appears more than 2 times in this day
            var employees := employeeCount.Keys;
            while employees != {} && valid {
                var emp :| emp in employees;
                if employeeCount[emp] > 2 {
                    valid := false;
                }
                employees := employees - {emp};
            }

            startIdx := startIdx + dayLength;
            dayIdx := dayIdx + 1;
        }
    }

    if valid {
        var tmpCall1 := IntToString(|dayCounts|);
        result := tmpCall1 + "\n";
        var i := 0;
        while i < |dayCounts| {
            if i > 0 {
                result := result + " ";
            }
            var tmpCall2 := IntToString(dayCounts[i]);
            result := result + tmpCall2;
            i := i + 1;
        }
        result := result + "\n";
    } else {
        result := "-1\n";
    }
}

method SplitLines(s: string) returns (lines: seq<string>)
{
    lines := [];
    var start := 0;
    var i := 0;
    while i <= |s| {
        if i == |s| || s[i] == '\n' {
            if i > start {
                lines := lines + [s[start..i]];
            }
            start := i + 1;
        }
        i := i + 1;
    }
}

method ParseInt(s: string) returns (n: int)
{
    n := 0;
    var negative := false;
    var i := 0;

    if |s| > 0 && s[0] == '-' {
        negative := true;
        i := 1;
    }

    while i < |s| {
        if '0' <= s[i] <= '9' {
            n := n * 10 + (s[i] as int - '0' as int);
        }
        i := i + 1;
    }

    if negative {
        n := -n;
    }
}

method ParseInts(s: string) returns (nums: seq<int>)
{
    nums := [];
    var start := 0;
    var i := 0;

    while i <= |s| {
        if i == |s| || s[i] == ' ' {
            if i > start {
                var numStr := s[start..i];
                var num := ParseInt(numStr);
                nums := nums + [num];
            }
            start := i + 1;
        }
        i := i + 1;
    }
}

method IntToString(n: int) returns (s: string)
{
    if n == 0 {
        s := "0";
        return;
    }

    var negative := n < 0;
    var num := if negative then -n else n;
    s := "";

    while num > 0 {
        var digit := num % 10;
        s := [('0' as int + digit) as char] + s;
        num := num / 10;
    }

    if negative {
        s := "-" + s;
    }
}