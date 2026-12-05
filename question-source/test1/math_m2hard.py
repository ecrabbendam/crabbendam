from common import *

QUESTIONS = [
mc(LIN1, "medium", None, "If x/3 + x/6 = 5, what is the value of x?",
   ["10", "2", "5", "7.5"],
   "Write with a common denominator: 2x/6 + x/6 = 3x/6 = x/2. So x/2 = 5 and x = 10."),

spr(PCT, "medium", "The price of a jacket was increased by 20%. Later, the new price was decreased by 20%. The final price is what percent of the original price?",
    ["96"],
    "Multiply by 1.20 and then by 0.80: 1.20 × 0.80 = 0.96. The final price is 96% of the original. (The changes do not cancel, because the 20% decrease is taken from a larger amount.)"),

mc(LIN2, "medium", None, "Line ℓ is perpendicular to the line y = −(2/3)x + 1 and passes through the point (0, −4). Which equation represents line ℓ?",
   ["y = (3/2)x − 4", "y = −(3/2)x − 4", "y = (2/3)x − 4", "y = −(2/3)x − 4"],
   "Perpendicular slopes are negative reciprocals. The negative reciprocal of −2/3 is 3/2. The line passes through (0, −4), so its y-intercept is −4: y = (3/2)x − 4."),

mc(EQX, "medium", None, "Which expression is equivalent to (4x²)(3x³)² / (6x⁴), for x ≠ 0?",
   ["6x⁴", "2x⁴", "6x⁵", "12x⁸"],
   "(3x³)² = 9x⁶. Then 4x² · 9x⁶ = 36x⁸. Dividing by 6x⁴ gives (36 ÷ 6)x⁸⁻⁴ = 6x⁴."),

mc(AREA, "medium", None, "A right circular cylinder has a radius of 3 centimeters and a height of 8 centimeters. What is the volume of the cylinder, in cubic centimeters?",
   ["72π", "24π", "36π", "48π"],
   "Volume = πr²h = π(3²)(8) = π(9)(8) = 72π cubic centimeters. (48π comes from using 2πrh, which is the lateral surface area.)"),

mc(SYS, "medium", None, "3x + 2y = 16\nx − 2y = 0\nIf (x, y) is the solution to the system of equations above, what is the value of x + y?",
   ["6", "8", "10", "12"],
   "Add the equations to eliminate y: 4x = 16, so x = 4. From x − 2y = 0, y = 2. So x + y = 6."),

mc(RATIO, "medium", None, "A cheetah runs at a speed of 30 meters per second. What is this speed in kilometers per hour? (1 kilometer = 1,000 meters)",
   ["108", "0.108", "8.3", "50"],
   "In one hour (3,600 seconds) the cheetah covers 30 × 3,600 = 108,000 meters, which is 108,000 ÷ 1,000 = 108 kilometers. So the speed is 108 kilometers per hour."),

mc(NLF, "hard", None, "The function f is defined by f(x) = (x − 3)(x + 5). What is the minimum value of f(x)?",
   ["−16", "−15", "−1", "15"],
   "The zeros are 3 and −5, so the vertex lies halfway between them at x = (3 + (−5)) ÷ 2 = −1. The minimum value is f(−1) = (−4)(4) = −16. (−15 is f(0), and −1 is the x-coordinate of the vertex.)"),

mc(INEQ, "hard", None, "y ≤ 2x + 1\ny > −x + 4\nWhich point (x, y) is a solution to the system of inequalities above?",
   ["(2, 3)", "(0, 0)", "(1, 3)", "(3, 8)"],
   "Test each point in both inequalities. (2, 3): 3 ≤ 5 is true and 3 > 2 is true. (0, 0) fails 0 > 4. (1, 3) fails 3 > 3. (3, 8) fails 8 ≤ 7."),

mc(DATA1, "hard", None, "A data set of 10 numbers has a mean of 18. When one number, 45, is removed from the data set, what is the mean of the remaining 9 numbers?",
   ["15", "13.5", "16.5", "18"],
   "The sum of the 10 numbers is 10 × 18 = 180. Removing 45 leaves 135, and 135 ÷ 9 = 15."),

spr(LINF, "hard", "For a linear function f, f(2) = 7 and f(6) = 19. What is the value of f(10)?",
    ["31"],
    "The slope is (19 − 7) ÷ (6 − 2) = 3. From x = 6 to x = 10, x increases by 4, so f increases by 3 × 4 = 12: f(10) = 19 + 12 = 31."),

mc(NLEQ, "hard", None, "y = x² − 4\ny = 3x\nIf (a, b) is a solution to the system of equations above and a > 0, what is the value of b?",
   ["12", "−1", "3", "4"],
   "Set x² − 4 = 3x, so x² − 3x − 4 = 0 and (x − 4)(x + 1) = 0. Since a > 0, a = 4, and b = 3(4) = 12. (4 is the value of a, not b.)"),

mc(TRIG, "hard", None, "In right triangle ABC, angle C is the right angle and cos A = 8/17. What is the value of tan A?",
   ["15/8", "8/15", "15/17", "17/8"],
   "cos A = adjacent/hypotenuse = 8/17, so take the adjacent side as 8 and the hypotenuse as 17. The opposite side is √(17² − 8²) = √(289 − 64) = √225 = 15. tan A = opposite/adjacent = 15/8."),

mc(MOE, "hard", None, "A town council surveyed a random sample of 500 residents and found that 42% of those surveyed support building a new park. The margin of error for the estimate is 3 percentage points. Which statement is the most appropriate conclusion?",
   ["It is plausible that between 39% and 45% of all residents of the town support building the park.",
    "Exactly 42% of all residents of the town support building the park.",
    "Between 39% and 45% of the 500 residents surveyed support building the park.",
    "A random sample of 1,000 residents would have a larger margin of error."],
   "The margin of error describes uncertainty about the whole population, so the true percentage for all residents is plausibly within 42% ± 3%. The sample percentage is known exactly (42%), it does not prove the population value is exactly 42%, and larger samples have smaller margins of error."),

spr(EQX, "hard", "(3x + a)(2x − 5) = 6x² + bx − 20\nIn the equation above, a and b are constants, and the equation is true for all values of x. What is the value of b?",
    ["-7", "−7"],
    "Expand the left side: 6x² − 15x + 2ax − 5a. The constant terms must match: −5a = −20, so a = 4. The x terms must match: b = −15 + 2a = −15 + 8 = −7."),

mc(STUDY, "hard", None, "Researchers recruited 200 adult volunteers who had mild headaches. They randomly assigned half of the volunteers to take a new medication and the other half to take a placebo. Volunteers who took the medication reported significantly faster relief than those who took the placebo. Which conclusion is best supported by the study?",
   ["The medication likely causes faster relief of mild headaches for adults similar to the volunteers.",
    "The medication likely causes faster relief of all types of headaches for all people.",
    "No conclusion about cause and effect can be drawn, because the volunteers were not a random sample of all adults.",
    "The placebo made the volunteers' headaches worse."],
   "Random assignment to treatment groups allows a cause-and-effect conclusion. Because the volunteers were not randomly selected from a larger population, the conclusion should be limited to people like the volunteers (adults with mild headaches), not everyone with any headache. Nothing shows the placebo made headaches worse."),

mc(CIRC, "hard", None, "A circle has a radius of 9 inches. What is the length, in inches, of an arc of the circle that is intercepted by a central angle of 80°?",
   ["4π", "2π", "8π", "18π"],
   "Arc length = (angle/360°) × 2πr = (80/360) × 2π(9) = (2/9) × 18π = 4π inches."),

mc(NLF, "hard", None, "The function f is defined by f(x) = 3(2)ˣ. The function g is defined by g(x) = f(x + 2). Which expression is equivalent to g(x)?",
   ["12(2)ˣ", "6(2)ˣ", "3(2)ˣ + 2", "3(4)ˣ"],
   "g(x) = 3(2)ˣ⁺² = 3 · 2ˣ · 2² = 3 · 4 · 2ˣ = 12(2)ˣ."),

spr(LAT, "hard", "In triangle ABC, point D lies on side AB and point E lies on side AC so that segment DE is parallel to side BC. If AD = 4, DB = 6, and DE = 6, what is the length of BC?",
    ["15"],
    "Because DE is parallel to BC, triangle ADE is similar to triangle ABC. AB = AD + DB = 10, so the scale factor from ADE to ABC is 10/4 = 2.5. BC = 2.5 × 6 = 15."),

spr(NLEQ, "hard", "What value of x satisfies the equation x − √x − 6 = 0?",
    ["9"],
    "Let u = √x, so x = u². The equation becomes u² − u − 6 = 0, or (u − 3)(u + 2) = 0. Since a square root cannot be negative, u = 3, so x = 9. Check: 9 − 3 − 6 = 0."),

mc(SYS, "hard", None, "ax + 3y = 8\n4x + 6y = 5\nIn the system of equations above, a is a constant. For what value of a does the system have no solution?",
   ["2", "1", "4", "8"],
   "A system has no solution when the lines are parallel but not identical. Multiply the first equation by 2: 2ax + 6y = 16. The y-coefficients now match, so the lines are parallel when 2a = 4, or a = 2. Since 16 ≠ 5, the lines are different, so there is no solution."),

spr(NLF, "hard", "The height h, in feet, of a ball t seconds after it is thrown upward is given by h(t) = −16t² + 64t + 5. What is the maximum height of the ball, in feet?",
    ["69"],
    "The maximum occurs at the vertex, t = −64 ÷ (2 × −16) = 2 seconds. h(2) = −16(4) + 64(2) + 5 = −64 + 128 + 5 = 69 feet."),
]
