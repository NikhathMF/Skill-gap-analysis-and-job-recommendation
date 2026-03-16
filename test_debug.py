import sys
print("Python path:", sys.executable)
print("Current directory files:")
import os
print(os.listdir('.'))
print("Utils folder files:")
print(os.listdir('utils'))

try:
    from utils.skill_matcher import SkillMatcher
    sm = SkillMatcher()
    print("SUCCESS! SkillMatcher created")
    print("Learning platforms:", len(sm.learning_platforms))
    print("Platforms:", sm.learning_platforms.keys())
except Exception as e:
    print("ERROR:", e)
    import traceback
    traceback.print_exc()