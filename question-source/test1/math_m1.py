from common import *

QUESTIONS = [
mc(LIN1, "easy", None, "If 3x + 7 = 22, what is the value of x?",
   ["5", "7", "29/3", "15"],
   "Subtract 7 from both sides: 3x = 15. Divide by 3: x = 5."),

mc(PCT, "easy", None, "What is 30% of 250?",
   ["75", "25", "50", "175"],
   "30% of 250 is 0.30 × 250 = 75."),

mc(LAT, "easy", None, "Two angles are supplementary. If one angle measures 68°, what is the measure of the other angle?",
   ["112°", "22°", "248°", "292°"],
   "Supplementary angles add to 180°, so the other angle is 180° − 68° = 112°. (22° would be the complement, which uses 90°.)"),

spr(LINF, "easy", "The function f is defined by f(x) = 4x − 9. What is the value of f(5)?",
    ["11"],
    "f(5) = 4(5) − 9 = 20 − 9 = 11."),

mc(EQX, "easy", None, "Which expression is equivalent to (2x + 3)(x − 4)?",
   ["2x² − 5x − 12", "2x² + 5x − 12", "2x² − 11x − 12", "2x² − 12"],
   "Multiply each term: 2x·x = 2x², 2x·(−4) = −8x, 3·x = 3x, 3·(−4) = −12. Combine −8x + 3x = −5x to get 2x² − 5x − 12."),

mc(RATIO, "easy", None, "A car travels 180 miles using 6 gallons of gasoline. At this rate, how many gallons of gasoline will the car use to travel 300 miles?",
   ["10", "3.6", "5", "6"],
   "The car gets 180 ÷ 6 = 30 miles per gallon. For 300 miles it needs 300 ÷ 30 = 10 gallons."),

mc(LIN2, "medium", None, "A line in the xy-plane passes through the points (0, 4) and (2, 10). Which equation represents this line?",
   ["y = 3x + 4", "y = 4x + 3", "y = 2x + 4", "y = 3x + 10"],
   "The slope is (10 − 4) ÷ (2 − 0) = 3, and the line crosses the y-axis at (0, 4), so the y-intercept is 4. The equation is y = 3x + 4."),

spr(SYS, "medium", "x + y = 12\nx − y = 4\nWhat is the value of x in the solution (x, y) to the system of equations above?",
    ["8"],
    "Add the equations: 2x = 16, so x = 8. (Then y = 4.)"),

mc(NLF, "medium", None, "The function f is defined by f(x) = x² − 6x + 5. At which points does the graph of y = f(x) cross the x-axis?",
   ["(1, 0) and (5, 0)", "(−1, 0) and (−5, 0)", "(0, 1) and (0, 5)", "(2, 0) and (3, 0)"],
   "The graph crosses the x-axis where f(x) = 0. Factor: x² − 6x + 5 = (x − 1)(x − 5) = 0, so x = 1 or x = 5. The points are (1, 0) and (5, 0)."),

mc(DATA1, "medium", None, "The data set below lists the number of books five students read over the summer.\n4, 7, 7, 9, 13\nHow much greater is the mean of the data set than the median?",
   ["1", "2", "3", "4"],
   "Mean = (4 + 7 + 7 + 9 + 13) ÷ 5 = 40 ÷ 5 = 8. The median (middle value) is 7. The difference is 8 − 7 = 1."),

spr(AREA, "medium", "A rectangle has a perimeter of 46 centimeters and a length of 15 centimeters. What is the area of the rectangle, in square centimeters?",
    ["120"],
    "Perimeter = 2(length + width), so 46 = 2(15 + w), 23 = 15 + w, and w = 8. Area = 15 × 8 = 120 square centimeters."),

mc(INEQ, "medium", None, "A gym charges a one-time sign-up fee of $25 plus $12 per month. Sam wants to spend no more than $150 in total. Which inequality represents the number of months, m, that Sam can be a member?",
   ["25 + 12m ≤ 150", "12 + 25m ≤ 150", "25 + 12m ≥ 150", "25m + 12m ≤ 150"],
   "The total cost is the $25 fee plus $12 for each of m months: 25 + 12m. “No more than $150” means the cost is less than or equal to 150."),

spr(NLEQ, "medium", "What is the positive solution to the equation x² = 4x + 21?",
    ["7"],
    "Rewrite as x² − 4x − 21 = 0 and factor: (x − 7)(x + 3) = 0. The solutions are 7 and −3, so the positive solution is 7."),

mc(LINF, "medium", None, "A tank holds 500 liters of water. Water drains from the tank at a constant rate of 20 liters per minute. Which function gives the volume of water V(t), in liters, remaining in the tank t minutes after it begins to drain?",
   ["V(t) = 500 − 20t", "V(t) = 20 − 500t", "V(t) = 500 + 20t", "V(t) = 480t"],
   "The tank starts at 500 liters and loses 20 liters each minute, so after t minutes it holds 500 − 20t liters."),

mc(PROB, "medium", None, "A school surveyed 200 tenth- and eleventh-grade students about whether they play a musical instrument. The results are shown in the table. If one of the students who plays an instrument is selected at random, what is the probability that the student is in eleventh grade?",
   ["11/20", "2/5", "11/25", "4/5"],
   "Only students who play an instrument count: 36 + 44 = 80. Of these, 44 are in eleventh grade, so the probability is 44/80 = 11/20.",
   table=tbl("Survey Results", ["Grade", "Plays an instrument", "Does not play", "Total"],
             [["10th", "36", "64", "100"], ["11th", "44", "56", "100"], ["Total", "80", "120", "200"]])),

mc(EQX, "medium", None, "Which expression is equivalent to (x² − 9)/(x + 3), for x ≠ −3?",
   ["x − 3", "x + 3", "x − 9", "x² − 3"],
   "x² − 9 is a difference of squares: (x + 3)(x − 3). Dividing by (x + 3) leaves x − 3."),

mc(TRIG, "medium", None, "In right triangle ABC, angle C is the right angle, BC = 5, and AC = 12. What is the value of sin A?",
   ["5/13", "5/12", "12/13", "13/5"],
   "The hypotenuse is AB = √(5² + 12²) = √169 = 13. The side opposite angle A is BC = 5, so sin A = opposite/hypotenuse = 5/13."),

mc(SYS, "hard", None, "2x + ky = 7\n6x + 15y = 21\nIn the system of equations above, k is a constant. For what value of k does the system have infinitely many solutions?",
   ["5", "1/3", "2", "3"],
   "The system has infinitely many solutions when one equation is a multiple of the other. Multiplying the first equation by 3 gives 6x + 3ky = 21. This matches the second equation when 3k = 15, so k = 5."),

spr(NLF, "hard", "A population of bacteria doubles every 3 hours. If there are 400 bacteria at the start, how many bacteria will there be after 12 hours?",
    ["6400", "6,400"],
    "12 hours contains 12 ÷ 3 = 4 doubling periods, so the population is 400 × 2⁴ = 400 × 16 = 6,400."),

spr(CIRC, "hard", "The equation of a circle in the xy-plane is x² + y² − 6x + 8y = 11. What is the radius of the circle?",
    ["6"],
    "Complete the square: (x² − 6x + 9) + (y² + 8y + 16) = 11 + 9 + 16, so (x − 3)² + (y + 4)² = 36. The radius is √36 = 6."),

mc(NLEQ, "hard", None, "In the equation x² − 10x + c = 0, c is a constant. For what value of c does the equation have exactly one real solution?",
   ["25", "5", "10", "100"],
   "A quadratic has exactly one real solution when its discriminant is 0: (−10)² − 4(1)(c) = 0, so 100 − 4c = 0 and c = 25. (Check: x² − 10x + 25 = (x − 5)².)"),

mc(NLF, "hard", None, "In the xy-plane, the graph of y = x² − 8x + k, where k is a constant, intersects the line y = 2 at exactly one point. What is the value of k?",
   ["18", "2", "14", "34"],
   "A parabola that opens upward touches a horizontal line at exactly one point only at its vertex. The vertex is at x = 8 ÷ 2 = 4, where y = 16 − 32 + k = k − 16. Setting k − 16 = 2 gives k = 18."),
]
