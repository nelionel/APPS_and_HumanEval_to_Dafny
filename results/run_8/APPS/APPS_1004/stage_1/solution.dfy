method solve(n: int, a: seq<int>) returns (result: seq<int>)
{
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
        result := [|dayCounts|] + dayCounts;
    } else {
        result := [-1];
    }
}