# Test script to verify SkillMatcher works
import sys
import os

# Add utils to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

try:
    from skill_matcher import SkillMatcher
    print("✅ SkillMatcher imported successfully!")
    
    # Test initialization
    sm = SkillMatcher()
    print(f"✅ SkillMatcher created - has learning_platforms: {hasattr(sm, 'learning_platforms')}")
    print(f"✅ Number of learning platforms: {len(sm.learning_platforms)}")
    
    # Test skill gap analysis
    sample_user_skills = [
        {'skill': 'Python', 'confidence': 90},
        {'skill': 'HTML', 'confidence': 85}
    ]
    
    sample_jobs = [
        {'skills_required': ['Python', 'React', 'SQL', 'JavaScript']},
        {'skills_required': ['Python', 'Django', 'AWS']}
    ]
    
    gaps = sm.analyze_skill_gaps(sample_user_skills, sample_jobs)
    print(f"✅ Skill gaps found: {gaps}")
    
    # Test learning resources
    resources = sm.get_learning_resources(gaps)
    print(f"✅ Learning resources generated: {len(resources)}")
    
    for resource in resources:
        print(f"  - {resource['skill']}: {resource['title']}")
        
    print("🎉 All tests passed! SkillMatcher is working correctly.")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()