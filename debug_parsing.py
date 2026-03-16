import sys
import os

# Add to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.ultra_strict_parser import UltraStrictResumeParser

def debug_resume_parsing():
    """Debug resume parsing with detailed output"""
    
    if len(sys.argv) > 1:
        resume_path = sys.argv[1]
    else:
        resume_path = input("Enter the path to your resume file: ")
    
    if not os.path.exists(resume_path):
        print(f"❌ File not found: {resume_path}")
        return
    
    print("=" * 70)
    print("🔍 ULTRA-STRICT RESUME PARSING DEBUG")
    print("=" * 70)
    
    parser = UltraStrictResumeParser()
    result = parser.parse_resume(resume_path)
    
    print("\n" + "📊 PARSING RESULTS:")
    print("-" * 50)
    
    if result['skills']:
        print(f"✅ VERIFIED SKILLS ({len(result['skills'])} found):")
        for i, skill in enumerate(result['skills'], 1):
            print(f"   {i}. {skill['skill']}")
            print(f"      Type: {skill['type']}")
            print(f"      Context: '{skill.get('context', 'N/A')}'")
            print()
    else:
        print("❌ NO SKILLS VERIFIED")
        print("   The parser could not find any explicitly mentioned skills.")
        print("   Make sure your skills are clearly listed in a skills section.")
    
    print(f"📝 Summary: {result['summary']}")
    
    # Show raw text snippet for verification
    if result['raw_text']:
        print("\n" + "📄 RESUME TEXT SNIPPET (first 300 chars):")
        print("-" * 50)
        print(result['raw_text'][:300] + "...")

if __name__ == "__main__":
    debug_resume_parsing()