"""4 Python errors every beginner hits: run each broken line, print the last traceback line, then the fix."""
import traceback
broken = {
 "TypeError":  "print('Age: ' + 25)",
 "IndexError": "nums = [1, 2, 3]\nprint(nums[3])",
 "NameError":  "total = 10\nprint(totl)",
 "ValueError": "print(int('abc'))",
}
fixed = {
 "TypeError":  "print('Age: ' + str(25))",
 "IndexError": "nums = [1, 2, 3]\nprint(nums[2])",
 "NameError":  "total = 10\nprint(total)",
 "ValueError": "try:\n    print(int('abc'))\nexcept ValueError:\n    print('not a number')",
}
for name, code in broken.items():
    try: exec(code, {})
    except Exception as e:
        print("BROKEN", traceback.format_exception_only(e)[-1].strip())
for name, code in fixed.items():
    print("FIXED ", name, "->", end=" "); exec(code, {})
