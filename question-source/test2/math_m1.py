from common import *

QUESTIONS = [
mc(LIN1, "easy", None, "If 4x − 6 = 18, what is the value of x?",
   ["6", "3", "4.5", "24"],
   "Add 6 to both sides: 4x = 24. Divide by 4: x = 6."),

mc(RATIO, "easy", None, "A recipe uses 2 cups of sugar for every 5 cups of flour. At this rate, how many cups of sugar are needed for 20 cups of flour?",
   ["8", "4", "5", "50"],
   "20 cups of flour is 4 times 5 cups, so the sugar is 4 times 2 cups: 8 cups."),

spr(PCT, "easy", "What is 15% of 80?",
    ["12"],
    "15% of 80 is 0.15 × 80 = 12."),

mc(LAT, "easy", None, "Two lines intersect at a point. One of the four angles formed measures 125°. What is the measure of an angle adjacent to it?",
   ["55°", "125°", "145°", "235°"],
   "Adjacent angles formed by two intersecting lines lie along a straight line, so they add to 180°: 180° − 125° = 55°. (The angle opposite the 125° angle also measures 125°, but it is not adjacent.)"),

mc(LINF, "easy", None, "The function f is defined by f(x) = 3x + 2. What is the value of f(−4)?",
   ["−10", "−14", "−2", "14"],
   "f(−4) = 3(−4) + 2 = −12 + 2 = −10."),

mc(EQX, "easy", None, "Which expression is equivalent to 5x² + 3x − 2x² + 4x?",
   ["3x² + 7x", "7x² + 7x", "3x² − x", "10x³"],
   "Combine like terms: 5x² − 2x² = 3x² and 3x + 4x = 7x. The result is 3x² + 7x. Terms with x² and x cannot be combined with each other."),

mc(LIN2, "medium", None, "A line in the xy-plane has a slope of −2 and passes through the point (3, 1). Which equation represents this line?",
   ["y = −2x + 7", "y = −2x − 5", "y = 2x − 5", "y = −2x + 1"],
   "Use y = mx + b with m = −2: 1 = −2(3) + b, so 1 = −6 + b and b = 7. The equation is y = −2x + 7."),

spr(SYS, "medium", "x + 2y = 10\n3x − 2y = 6\nIf (x, y) is the solution to the system of equations above, what is the value of x + y?",
    ["7"],
    "Add the equations to eliminate y: 4x = 16, so x = 4. Substitute: 4 + 2y = 10, so y = 3. Then x + y = 7."),

mc(NLF, "medium", None, "The function f is defined by f(x) = (x − 2)² + 5. What is the minimum value of f(x)?",
   ["5", "−2", "2", "7"],
   "A square is never negative, so (x − 2)² is smallest (0) when x = 2. Then f(2) = 0 + 5 = 5. The minimum value is 5 (it occurs at x = 2)."),

mc(DATA1, "medium", None, "A data set consists of the values 4, 6, 6, 8, and 11. A new value, 25, is added to the data set. Which statement about the mean and median of the data set is true?",
   ["Both the mean and the median increase, and the mean increases by more.",
    "The mean increases, and the median stays the same.",
    "The mean increases, and the median decreases.",
    "Both the mean and the median increase by the same amount."],
   "Before: mean = 35 ÷ 5 = 7, median = 6. After adding 25: the values are 4, 6, 6, 8, 11, 25, so the mean = 60 ÷ 6 = 10 and the median = (6 + 8) ÷ 2 = 7. The mean rises by 3 and the median by 1. A large outlier pulls the mean much more than the median."),

spr(AREA, "medium", "A rectangular fish tank is 50 centimeters long, 30 centimeters wide, and 40 centimeters tall. It is filled with water to a depth of 30 centimeters. How many liters of water are in the tank? (1 liter = 1,000 cubic centimeters)",
    ["45"],
    "The water forms a box 50 cm by 30 cm by 30 cm (use the water depth, not the tank height): 50 × 30 × 30 = 45,000 cubic centimeters. Divide by 1,000 to get 45 liters."),

mc(INEQ, "medium", None, "Maria has $60 on a cafeteria card and spends $4.50 on lunch each school day. Which inequality represents the number of days, d, that Maria can buy lunch and still have at least $15 left on the card?",
   ["60 − 4.5d ≥ 15", "60 − 4.5d ≤ 15", "4.5d − 60 ≥ 15", "60 + 4.5d ≥ 15"],
   "After d lunches, the card has 60 − 4.5d dollars. “At least $15” means this amount is greater than or equal to 15."),

mc(NLEQ, "medium", None, "What are the solutions to the equation x² − 2x − 15 = 0?",
   ["x = −3 and x = 5", "x = 3 and x = −5", "x = −3 and x = −5", "x = 3 and x = 5"],
   "Factor: find two numbers that multiply to −15 and add to −2. They are −5 and 3, so (x − 5)(x + 3) = 0, giving x = 5 or x = −3. Check: 25 − 10 − 15 = 0 and 9 + 6 − 15 = 0."),

mc(LINF, "medium", None, "The monthly cost C, in dollars, of a phone plan is given by C(m) = 0.10m + 25, where m is the number of minutes of international calls made that month. What is the best interpretation of 25 in this context?",
   ["The cost of the plan for a month with no international calls",
    "The cost of each minute of international calls",
    "The number of minutes of international calls included each month",
    "The total cost of the plan after 10 minutes of international calls"],
   "When m = 0, C(0) = 25. So 25 is the monthly cost before any international minutes are added. The cost per minute is 0.10, and 25 is not a number of minutes."),

spr(PROB, "medium", "A survey asked 160 students whether they play on a school sports team. The results are shown in the table. If one of the tenth-grade students surveyed is chosen at random, what is the probability that the student plays on a school sports team?",
    ["5/8", ".625", "0.625"],
    "Only tenth graders count. There are 50 + 30 = 80 tenth graders, and 50 of them play on a team. The probability is 50/80 = 5/8 = 0.625.",
    table=tbl("Survey Results", ["Grade", "Plays on a team", "Does not play", "Total"],
              [["Ninth", "42", "38", "80"], ["Tenth", "50", "30", "80"], ["Total", "92", "68", "160"]])),

mc(EQX, "medium", None, "Which expression is equivalent to (x³y²)(x²y)²?",
   ["x⁷y⁴", "x⁶y⁴", "x⁷y³", "x¹²y⁴"],
   "First square x²y: (x²y)² = x⁴y². Then multiply by x³y² and add exponents of like bases: x³⁺⁴ y²⁺² = x⁷y⁴."),

mc(TRIG, "medium", None, "In right triangle PQR, angle R is the right angle, PR = 8, and PQ = 17. What is the value of sin Q?",
   ["8/17", "8/15", "15/17", "17/8"],
   "PQ is the hypotenuse because it is opposite the right angle. The side opposite angle Q is PR = 8. So sin Q = opposite ÷ hypotenuse = 8/17. (The third side is QR = 15, since 8² + 15² = 17², but it is not needed.)"),

mc(SYS, "hard", None, "4x − 6y = 10\ny = (2/3)x + c\nIn the system of equations above, c is a constant. For what value of c does the system have infinitely many solutions?",
   ["−5/3", "5/3", "−3/5", "10/3"],
   "Infinitely many solutions means both equations describe the same line. Solve the first for y: −6y = −4x + 10, so y = (2/3)x − 10/6 = (2/3)x − 5/3. The slopes already match, so c must equal −5/3."),

mc(NLF, "hard", None, "The value V, in dollars, of a car t years after it was purchased is modeled by V(t) = 24,000(0.85)ᵗ. Which statement is the best interpretation of 0.85 in this context?",
   ["The value of the car decreases by 15% each year.",
    "The value of the car decreases by 85% each year.",
    "The value of the car decreases by $0.85 each year.",
    "The car will be worth 85% of its purchase price after 15 years."],
   "Each year the value is multiplied by 0.85, so it keeps 85% of its value and loses 15%. It does not lose 85%, the decrease is a percent rather than a fixed dollar amount, and after one year (not 15) it is worth 85% of the purchase price."),

spr(CIRC, "hard", "Points A and B lie on a circle with center O and radius 6. The length of arc AB (the shorter arc) is 4π. What is the measure, in degrees, of angle AOB?",
    ["120"],
    "The circumference is 2π(6) = 12π. The arc is 4π ÷ 12π = 1/3 of the circle, so the central angle is 1/3 of 360°, which is 120°."),

mc(NLEQ, "hard", None, "y = x² + 3\ny = 2x + k\nIn the system of equations above, k is a constant. For what value of k does the system have exactly one real solution?",
   ["2", "−2", "0", "1"],
   "Set the expressions equal: x² + 3 = 2x + k, or x² − 2x + (3 − k) = 0. Exactly one solution means the discriminant is 0: (−2)² − 4(1)(3 − k) = 0, so 4 − 12 + 4k = 0 and k = 2. (The line y = 2x + 2 touches the parabola only at (1, 4).)"),

spr(NLF, "hard", "The function f is defined by f(x) = ax² + 12x + c, where a and c are constants. The vertex of the graph of y = f(x) in the xy-plane is (−2, 7). What is the value of a + c?",
    ["22"],
    "The x-coordinate of the vertex is −b/(2a) = −12/(2a) = −2, so 2a = 6 and a = 3. Then f(−2) = 3(4) + 12(−2) + c = 12 − 24 + c = 7, so c = 19. a + c = 3 + 19 = 22."),
]
