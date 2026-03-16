import re
import os
from typing import List, Dict

class UltraStrictResumeParser:
    def __init__(self):
        self.skill_keywords = self._load_skill_keywords()
    
    def _load_skill_keywords(self) -> Dict[str, List[str]]:
        """Load skill keywords"""
        return {
            'technical': [
                # Programming Languages
                'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go',
                'swift', 'kotlin', 'r', 'scala', 'typescript', 'matlab',
                # Web Development
                'html', 'css', 'react', 'angular', 'vue', 'bootstrap', 'jquery',
                'node.js', 'express', 'django', 'flask', 'spring',
                # Database
                'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'oracle',
                # Cloud & DevOps
                'aws', 'azure', 'google cloud', 'docker', 'kubernetes', 'jenkins',
                'git', 'terraform',
                # Data Science
                'machine learning', 'artificial intelligence', 'data analysis',
                'data analytics', 'deep learning', 'statistics', 'tableau',
                'power bi', 'excel', 'pandas', 'numpy', 'scikit-learn',
                'tensorflow', 'pytorch', 'data visualization'
            ],
            'business': [
                'project management', 'business development', 'strategic planning',
                'market research', 'financial analysis', 'budgeting', 'forecasting',
                'risk management', 'supply chain', 'operations management',
                'business strategy', 'stakeholder management', 'leadership',
                'digital marketing', 'social media marketing', 'seo',
                'content marketing', 'email marketing', 'market analysis',
                'sales strategy', 'customer relationship', 'brand management'
            ],
            'soft': [
                'communication', 'teamwork', 'leadership', 'problem solving',
                'critical thinking', 'time management', 'adaptability', 'creativity',
                'collaboration', 'presentation', 'negotiation', 'decision making'
            ]
        }
    
    def parse_resume(self, filepath: str) -> Dict:
        """EXTREME STRICT parsing - ONLY from explicit skills sections"""
        print(f"🔍 EXTREME STRICT PARSING: {filepath}")
        
        try:
            text = self._extract_text(filepath)
            if not text or len(text.strip()) < 50:
                return self._get_empty_result("Resume text too short or unreadable")
            
            # Clean text
            clean_text = self._clean_text(text)
            text_lower = clean_text.lower()
            
            print(f"📄 Resume text sample: {text_lower[:500]}...")
            
            # Extract ONLY skills from explicit skills sections
            skills = self._extract_skills_extreme_strict(text_lower)
            
            return {
                'skills': skills,
                'experience': {'years': 0, 'level': 'To be determined'},
                'education': {'level': 'Not specified', 'field': 'Not specified'},
                'summary': self._generate_summary(skills),
                'raw_text': clean_text[:500] + "..." if len(clean_text) > 500 else clean_text
            }
            
        except Exception as e:
            print(f"❌ Parser error: {e}")
            return self._get_empty_result(f"Error parsing resume: {str(e)}")
    
    def _extract_skills_extreme_strict(self, text_lower: str) -> List[Dict]:
        """EXTREME STRICT - Only skills from explicit skills sections"""
        found_skills = []
        
        print("🎯 EXTREME STRICT: Only checking explicit skills sections")
        
        # Find ALL skills sections
        skills_sections = self._find_all_skills_sections(text_lower)
        
        if not skills_sections:
            print("❌ No explicit skills sections found in resume")
            return []
        
        print(f"📋 Found {len(skills_sections)} skills sections")
        
        # Extract skills ONLY from these sections
        for section in skills_sections:
            print(f"🔍 Scanning skills section: {section[:100]}...")
            section_skills = self._extract_from_section(section)
            found_skills.extend(section_skills)
        
        # Remove duplicates
        unique_skills = []
        seen_skills = set()
        for skill in found_skills:
            if skill['skill'].lower() not in seen_skills:
                unique_skills.append(skill)
                seen_skills.add(skill['skill'].lower())
        
        print(f"🎯 TOTAL SKILLS FOUND: {len(unique_skills)}")
        for skill in unique_skills:
            print(f"   ✅ {skill['skill']} ({skill['type']})")
        
        return unique_skills
    
    def _find_all_skills_sections(self, text_lower: str) -> List[str]:
        """Find ALL explicit skills sections in the resume"""
        sections = []
        
        # Common skills section headers (case insensitive)
        skill_headers = [
            r'skills?\s*[:\-]',
            r'technical skills?\s*[:\-]', 
            r'programming skills?\s*[:\-]',
            r'technologies?\s*[:\-]',
            r'technical competencies?\s*[:\-]',
            r'competencies?\s*[:\-]',
            r'expertise\s*[:\-]',
            r'qualifications?\s*[:\-]',
            r'core competencies?\s*[:\-]',
            r'key skills?\s*[:\-]'
        ]
        
        for header in skill_headers:
            # Look for section after header until next section or end
            pattern = header + r'\s*\n*(.+?)(?=\n\s*\n|\n[A-Z][A-Za-z ]{3,}\s*[:\-]|\n\s*[A-Z][A-Za-z ]{3,}\s*[:\-]|$)'
            matches = re.finditer(pattern, text_lower, re.DOTALL | re.IGNORECASE)
            
            for match in matches:
                section_content = match.group(1).strip()
                if section_content and len(section_content) > 10:  # Meaningful content
                    sections.append(section_content)
                    print(f"   📍 Found skills section with header: {header}")
        
        return sections
    
    def _extract_from_section(self, section_text: str) -> List[Dict]:
        """Extract skills from a specific skills section"""
        skills_found = []
        
        # Clean the section text
        clean_section = re.sub(r'[•\-*]\s*', ' ', section_text)  # Remove bullet points
        clean_section = re.sub(r'\s+', ' ', clean_section)  # Normalize whitespace
        
        # Split by common separators
        potential_skills = re.split(r'[,;|]|\band\b', clean_section)
        
        for item in potential_skills:
            item_clean = item.strip()
            if not item_clean or len(item_clean) < 2:
                continue
                
            # Check if this item matches any known skill
            skill_info = self._identify_skill(item_clean)
            if skill_info:
                skills_found.append(skill_info)
                print(f"      ✅ Identified: {item_clean} -> {skill_info['skill']}")
        
        return skills_found
    
    def _identify_skill(self, text: str) -> Dict:
        """Identify if text matches a known skill"""
        text_lower = text.lower().strip()
        
        # Direct exact match
        for skill_type, skills in self.skill_keywords.items():
            for skill in skills:
                # Exact match (most strict)
                if text_lower == skill:
                    return {
                        'skill': self._format_skill_name(skill),
                        'type': skill_type,
                        'confidence': 'exact_match'
                    }
                
                # Match with word boundaries
                pattern = r'\b' + re.escape(skill) + r'\b'
                if re.search(pattern, text_lower):
                    return {
                        'skill': self._format_skill_name(skill),
                        'type': skill_type,
                        'confidence': 'word_match'
                    }
        
        return None
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.,;:!?()\-]', '', text)
        return text.strip()
    
    def _format_skill_name(self, skill: str) -> str:
        """Format skill names properly"""
        formatting_map = {
            'r': 'R Programming',
            'js': 'JavaScript',
            'ts': 'TypeScript',
            'c++': 'C++',
            'c#': 'C#',
            'node.js': 'Node.js',
            'express': 'Express.js',
            'vue': 'Vue.js',
            'react': 'React',
            'power bi': 'Power BI',
            'ci/cd': 'CI/CD',
            'postgresql': 'PostgreSQL',
            'mongodb': 'MongoDB',
            'aws': 'AWS',
            'gcp': 'Google Cloud',
            'ml': 'Machine Learning',
            'ai': 'Artificial Intelligence'
        }
        return formatting_map.get(skill, skill.title())
    
    def _extract_text(self, filepath: str) -> str:
        """Extract text from file"""
        try:
            ext = os.path.splitext(filepath)[1].lower()
            
            if ext == '.pdf':
                return self._extract_pdf(filepath)
            elif ext in ['.docx', '.doc']:
                return self._extract_docx(filepath)
            else:
                return self._extract_txt(filepath)
        except Exception as e:
            print(f"❌ Text extraction error: {e}")
            return ""
    
    def _extract_pdf(self, filepath: str) -> str:
        """Extract text from PDF"""
        try:
            import PyPDF2
            with open(filepath, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                return text
        except Exception as e:
            print(f"❌ PDF extraction failed: {e}")
            return ""
    
    def _extract_docx(self, filepath: str) -> str:
        """Extract text from DOCX"""
        try:
            from docx import Document
            doc = Document(filepath)
            return "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            print(f"❌ DOCX extraction failed: {e}")
            return ""
    
    def _extract_txt(self, filepath: str) -> str:
        """Extract text from TXT"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            print(f"❌ TXT extraction failed: {e}")
            return ""
    
    def _generate_summary(self, skills: List[Dict]) -> str:
        """Generate summary based on actual found skills"""
        if not skills:
            return "No skills detected. Please add an explicit 'Skills:' section to your resume with your technical, business, and soft skills listed."
        
        tech_count = len([s for s in skills if s['type'] == 'technical'])
        business_count = len([s for s in skills if s['type'] == 'business'])
        soft_count = len([s for s in skills if s['type'] == 'soft'])
        
        return f"Found {tech_count} technical, {business_count} business, and {soft_count} soft skills from explicit skills sections"
    
    def _get_empty_result(self, reason: str) -> Dict:
        """Return empty result"""
        return {
            'skills': [],
            'experience': {'years': 0, 'level': 'To be determined'},
            'education': {'level': 'Not specified', 'field': 'Not specified'},
            'summary': reason,
            'raw_text': ''
        }

def parse_resume(filepath: str) -> Dict:
    parser = UltraStrictResumeParser()
    return parser.parse_resume(filepath)