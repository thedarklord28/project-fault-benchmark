##27 DEC: PART 1 - TANK AND PUMP
-Did: 
    started with the code for the tank and pump, pumps when falls below 40 and stops when above 60. appends water level at each "second" to history which is used for plotting
-Expected: 
    plot shud look like mountains? with peaks and drops but doesnt go below 40 cause it starts at 50 and pumping begins when it falls below 40
-Got:
    expected plot. valley is at 39.5 since the drip rate is 0.5, and it begins pumping only when it falls BELOW 40, not at 40
-Confused about:
    why do we need 2 limits, why not just switch at some level? 40 and 60 are not even like the upper and lower limits so why
    CLARIFIED: helps prevent constant switching bw levels, checked in simulation by setting both values to 50. high no of crests and valleys within a very small gap of 50.5 and 49.5. widening the gap reduces the no of switches but increases the swing in level for the same period of time and vice versa
-Next: Add Noise

##27&28 DEC: PART 2 - ADD NOISE
-Did: 
    so far, the controller reads the pure level of water in the tank, now we add noise of a sensor so it no longer sees the true value, but only what the sensor tells it. 
    used an rng with seed and a normal distribution to add variation ie both process and measurement noise

    added the switches

-Expected:
    graph should look more or less the same with very slight variations in the process and slightly more significant variations in the measurements. sensor should follow the true value but with more noise
    
    lesser "gap" more switches. unsure how noise will be affected
-Got:
    as expected

    5 switches for 40/60
    180 switches for 50/50 with insane noise in both true and sensor value
    2 switches for 20/80 with much less noise in both true and sensor value
    
-Confused about:
    nothing

    why does noise increase with reduced gap
    CLARIFIED: noise DOES NOT CHANGE, it remains the same. it LOOKS bigger simply because of the smaller limits of the y axis in 50 50

-Next: Add faults

##29 DEC: PART 3 - ADD FAULTS
-Did: 
    2 types of faults to be added
        PHYSICAL FAULT: leak
        INFORMATION FAULT: stuck
    add var fault for abv and onset to control the onset time
    added a flag to chk if fault is selected and if fault is onset
    if flag is true then based on the fault do the following:
        if leak, add a further drop of 0.15 in level
        if stuck, then sensor stops changing

-Expected:
    for leak, the true value and sensor slope down more compared to earlier
    for stuck, sensor value remains unchange, tue value unchanged
    
-Got:
    as expected
    when the sensor gets stuck, the true level keeps increasing or decreasing based on what was happening earlier since the reading is stuck and thats what the controller reads
    
    
-Confused about:
    do we need to handle when the sensor is stuck and the level goes below 0 or above 100 or do we leave it as is?
    CLARIFIED: done in the next part

-Next: Add threshold alarm

##29 DEC: PART 4 - ADD THRESHOLD ALARM
-Did: 
    any reading outside the normal high and low limits can automatically be flagged as some error
    add an alarm for this

-Expected:
    
    
-Got:
    
    
    
-Confused about:
    

-Next: 



