import sys
import os

# Add to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.ultra_strict_parser import UltraStrictResumeParser

def debug_skills_detection():
    """Debug exactly how skills are being detected"""
    
    if len(sys.argv) > 1:
        resume_path = sys.argv[1]
    else:
        resume_path = input("Enter the path to your resume file: ")
    
    if not os.path.exists(resume_path):
        print(f"❌ File not found: {resume_path}")
        return
    
    print("=" * 70)
    print("🔍 DEBUGGING SKILLS DETECTION")
    print("=" * 70)
    
    parser = UltraStrictResumeParser()
    result = parser.parse_resume(resume_path)
    
    print("\n" + "📊 FINAL RESULTS:")
    print("-" * 50)
    
    if result['skills']:
        print(f"✅ Skills found: {len(result['skills'])}")
        for skill in result['skills']:
            print(f"   - {skill['skill']} ({skill['type']})")
    else:
        print("❌ NO skills detected")
        print("   Make sure your resume has a clear 'Skills:' section")
    
    print(f"\n📝 Summary: {result['summary']}")

if __name__ == "__main__":
    debug_skills_detection()