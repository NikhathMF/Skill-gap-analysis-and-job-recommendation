class SkillMatcher:
    def __init__(self):
        print("=== Enhanced SkillMatcher for All Engineering Branches ===")
        self.learning_platforms = self.initialize_comprehensive_learning_platforms()

    def initialize_comprehensive_learning_platforms(self):
        """Initialize REAL learning platforms for all skills"""
        return {
            # Programming & CS
            'python': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/python', 'title': 'Python for Everybody', 'level': 'Beginner', 'free': True},
                {'platform': 'freeCodeCamp', 'url': 'https://www.freecodecamp.org/learn/scientific-computing-with-python/', 'title': 'Scientific Computing with Python', 'level': 'Beginner', 'free': True},
            ],
            'java': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/java', 'title': 'Java Programming', 'level': 'Beginner', 'free': False},
                {'platform': 'Udemy', 'url': 'https://www.udemy.com/course/java-tutorial/', 'title': 'Java Programming Masterclass', 'level': 'Beginner', 'free': False},
            ],
            'javascript': [
                {'platform': 'freeCodeCamp', 'url': 'https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/', 'title': 'JavaScript Algorithms', 'level': 'Beginner', 'free': True},
            ],
            'c++': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/cpp', 'title': 'C++ Programming', 'level': 'Beginner', 'free': False},
            ],
            
            # Web Development
            'html': [
                {'platform': 'freeCodeCamp', 'url': 'https://www.freecodecamp.org/learn/responsive-web-design/', 'title': 'HTML & CSS', 'level': 'Beginner', 'free': True},
            ],
            'css': [
                {'platform': 'freeCodeCamp', 'url': 'https://www.freecodecamp.org/learn/responsive-web-design/', 'title': 'HTML & CSS', 'level': 'Beginner', 'free': True},
            ],
            'react': [
                {'platform': 'React Official', 'url': 'https://reactjs.org/tutorial', 'title': 'React Tutorial', 'level': 'Beginner', 'free': True},
            ],
            
            # Data Science
            'data analysis': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/professional-certificates/google-data-analytics', 'title': 'Google Data Analytics', 'level': 'Beginner', 'free': False},
                {'platform': 'Kaggle', 'url': 'https://www.kaggle.com/learn', 'title': 'Data Analysis Courses', 'level': 'Beginner', 'free': True},
            ],
            'machine learning': [
                {'platform': 'Coursera', 'url': 'https://coursera.org/learn/machine-learning', 'title': 'Machine Learning by Andrew Ng', 'level': 'Intermediate', 'free': False},
            ],
            'sql': [
                {'platform': 'Khan Academy', 'url': 'https://khanacademy.org/sql', 'title': 'Intro to SQL', 'level': 'Beginner', 'free': True},
            ],
            
            # Electronics & Embedded
            'embedded systems': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/embedded-systems', 'title': 'Embedded Systems', 'level': 'Intermediate', 'free': False},
                {'platform': 'edX', 'url': 'https://www.edx.org/learn/embedded-systems', 'title': 'Embedded Systems Fundamentals', 'level': 'Beginner', 'free': True},
            ],
            'arduino': [
                {'platform': 'Arduino Official', 'url': 'https://www.arduino.cc/en/Tutorial/HomePage', 'title': 'Arduino Tutorials', 'level': 'Beginner', 'free': True},
            ],
            'circuit design': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/circuit-analysis', 'title': 'Circuit Analysis', 'level': 'Intermediate', 'free': False},
            ],
            'matlab': [
                {'platform': 'MathWorks', 'url': 'https://matlabacademy.mathworks.com/', 'title': 'MATLAB Onramp', 'level': 'Beginner', 'free': True},
            ],
            
            # Mechanical Engineering
            'cad': [
                {'platform': 'SolidWorks', 'url': 'https://www.solidworks.com/support/training', 'title': 'SolidWorks Tutorials', 'level': 'Beginner', 'free': True},
                {'platform': 'AutoDesk', 'url': 'https://www.autodesk.com/learn', 'title': 'AutoCAD Learning', 'level': 'Beginner', 'free': True},
            ],
            'ansys': [
                {'platform': 'ANSYS', 'url': 'https://www.ansys.com/training-center', 'title': 'ANSYS Training', 'level': 'Intermediate', 'free': True},
            ],
            'finite element analysis': [
                {'platform': 'edX', 'url': 'https://www.edx.org/learn/finite-element-analysis', 'title': 'FEA Fundamentals', 'level': 'Advanced', 'free': False},
            ],
            
            # Civil Engineering
            'structural analysis': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/structural-analysis', 'title': 'Structural Analysis', 'level': 'Intermediate', 'free': False},
            ],
            'autocad': [
                {'platform': 'AutoDesk', 'url': 'https://www.autodesk.com/learn', 'title': 'AutoCAD Tutorials', 'level': 'Beginner', 'free': True},
            ],
            'project management': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/project-management', 'title': 'Project Management', 'level': 'Beginner', 'free': False},
            ],
            
            # Electrical Engineering
            'power systems': [
                {'platform': 'edX', 'url': 'https://www.edx.org/learn/power-systems', 'title': 'Power Systems Analysis', 'level': 'Advanced', 'free': False},
            ],
            'control systems': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/control-systems', 'title': 'Control Systems', 'level': 'Intermediate', 'free': False},
            ],
            
            # Professional Skills
            'communication': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/communication-skills', 'title': 'Communication Skills', 'level': 'All Levels', 'free': False},
            ],
            'problem solving': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/problem-solving', 'title': 'Creative Problem Solving', 'level': 'All Levels', 'free': False},
            ],
            'leadership': [
                {'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/leadership', 'title': 'Leadership Skills', 'level': 'All Levels', 'free': False},
            ],
        }

    def analyze_skill_gaps(self, user_skills, jobs):
        """Analyze REAL gaps between user skills and job requirements"""
        print("=== Analyzing REAL Skill Gaps ===")
        
        # Extract user skill names (only from resume)
        user_skill_names = [skill['skill'].lower() for skill in user_skills]
        print(f"🎯 User's ACTUAL skills from resume: {user_skill_names}")
        
        all_gaps = set()
        
        for job in jobs:
            job_skills = job.get('skills_required', [])
            job_skills_lower = [s.lower() for s in job_skills]
            
            print(f"Job: {job['title']}")
            print(f"Job requires: {job_skills_lower}")
            
            # Find skills user is missing for this job
            for job_skill in job_skills_lower:
                if job_skill not in user_skill_names:
                    # Only add meaningful skills (not generic ones)
                    if job_skill not in ['technical skills', 'skills not specified', 'technical skills required', 'skills will be discussed in interview']:
                        all_gaps.add(job_skill)
            
            # Calculate REAL match percentage
            total_skills = len(job_skills_lower)
            if total_skills > 0:
                matching_skills = []
                for job_skill in job_skills_lower:
                    if job_skill in user_skill_names:
                        matching_skills.append(job_skill)
                
                match_percentage = (len(matching_skills) / total_skills) * 100
                job['match_percentage'] = round(match_percentage)
                print(f"Matching skills: {matching_skills}")
                print(f"Match percentage: {job['match_percentage']}%")
            else:
                job['match_percentage'] = 0
        
        gaps_list = list(all_gaps)
        print(f"🎯 Skill gaps found: {gaps_list}")
        return gaps_list[:6]  # Return top 6 gaps

    def get_learning_resources(self, missing_skills):
        """Get REAL learning resources for missing skills"""
        print(f"🎯 Getting learning resources for: {missing_skills}")
        
        resources = []
        
        for skill in missing_skills:
            skill_lower = skill.lower()
            
            if skill_lower in self.learning_platforms:
                for resource in self.learning_platforms[skill_lower]:
                    resources.append({
                        'skill': skill.title(),
                        'title': resource['title'],
                        'platform': resource['platform'],
                        'url': resource['url'],
                        'level': resource['level'],
                        'free': resource.get('free', True),
                        'fun_message': f"Learn {skill.title()} to boost your career opportunities!"
                    })
            else:
                # Create Google search for skills not in our database
                resources.append({
                    'skill': skill.title(),
                    'title': f'Learn {skill.title()} - Complete Guide',
                    'platform': 'Various Platforms',
                    'url': f'https://www.google.com/search?q=learn+{skill.replace(" ", "+")}+online+course+free',
                    'level': 'Beginner',
                    'free': True,
                    'fun_message': f"Master {skill.title()} with these comprehensive learning resources!"
                })
        
        print(f"🎁 Generated {len(resources)} learning resources")
        return resources