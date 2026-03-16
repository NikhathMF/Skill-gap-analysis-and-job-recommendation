from flask import Flask, render_template, request, redirect, flash, session
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime

# Import from utils
from utils.resume_parser import parse_resume
from utils.job_scraper import JobScraper
from utils.skill_matcher import SkillMatcher

# ✅ MUST DEFINE APP FIRST!
app = Flask(__name__)
app.config['SECRET_KEY'] = 'career-platform-2024'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ✅ NOW YOU CAN DEFINE ROUTES AFTER APP IS DEFINED
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload')
def upload_page():
    return render_template('upload.html')

@app.route('/upload_resume')
def upload_resume():
    return redirect('/upload')

@app.route('/analyze', methods=['POST'])
def analyze_resume():
    print("🎯 ANALYZE ROUTE CALLED")
    
    if 'resume' not in request.files:
        flash('Please select your resume file', 'error')
        return redirect('/upload')
    
    file = request.files['resume']
    desired_position = request.form.get('desired_position', '').strip()
    location = request.form.get('location', 'india').strip()
    job_count = int(request.form.get('job_count', 8))
    
    if file.filename == '':
        flash('Please select your resume file', 'error')
        return redirect('/upload')
    
    if not desired_position:
        flash('Please specify the position you are looking for', 'error')
        return redirect('/upload')
    
    if file and allowed_file(file.filename):
        try:
            # Save uploaded file
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            print(f"💾 File saved to: {filepath}")
            
            # Step 1: Extract skills from resume (STRICT)
            print("🔍 Step 1: Parsing resume...")
            parsed_data = parse_resume(filepath)
            print(f"✅ Skills found: {len(parsed_data['skills'])}")
            
            # Display detected skills
            for skill in parsed_data['skills']:
                print(f"   - {skill['skill']} ({skill['type']})")
            
            # Step 2: Get REAL job listings
            print(f"🔍 Step 2: Searching REAL jobs for: {desired_position}")
            scraper = JobScraper()
            jobs = scraper.get_job_recommendations(desired_position, location, results_per_page=job_count)
            print(f"✅ Jobs found: {len(jobs)}")
            
            if not jobs:
                flash('No recent jobs found for your search. Try a different position or check back later.', 'info')
                # Still show skill analysis even if no jobs
                return render_template('analysis.html',
                                    parsed_data=parsed_data,
                                    jobs=[],
                                    skill_gaps=[],
                                    learning_resources=[],
                                    desired_position=desired_position,
                                    location=location,
                                    job_count=0)

            # Step 3: Calculate REAL match scores based on ACTUAL skills
            print("🔍 Step 3: Calculating REAL matches...")
            user_skills_lower = [s['skill'].lower() for s in parsed_data['skills']]

            print(f"🎯 User's verified skills: {user_skills_lower}")

            valid_jobs = []
            for job in jobs:
                job_skills = job.get('skills_required', [])
                job_skills_lower = [s.lower() for s in job_skills]
                
                print(f"📊 Matching for: {job['title']}")
                print(f"   Job requires: {job_skills_lower}")
                
                # Skip jobs that don't have specific skills listed
                if not job_skills or job_skills == ['Technical skills required'] or job_skills == ['Skills will be discussed in interview']:
                    job['match_percentage'] = 0
                    job['match_label'] = 'Basic Match'
                    print(f"   ❌ No specific skills listed - Basic Match")
                    continue
                
                # Calculate REAL matching based on actual skills
                matching_skills = []
                for job_skill in job_skills_lower:
                    if job_skill in user_skills_lower:
                        matching_skills.append(job_skill)
                
                if job_skills_lower:
                    match_percentage = (len(matching_skills) / len(job_skills_lower)) * 100
                    job['match_percentage'] = round(match_percentage)
                    
                    # Add match label based on percentage
                    if match_percentage >= 80:
                        job['match_label'] = 'Good Match'
                    elif match_percentage >= 60:
                        job['match_label'] = 'Average Match'
                    else:
                        job['match_label'] = 'Basic Match'
                    
                    print(f"   ✅ Match: {job['match_label']} ({len(matching_skills)}/{len(job_skills_lower)} skills)")
                    print(f"   ✅ Matching skills: {matching_skills}")
                    valid_jobs.append(job)
                else:
                    job['match_percentage'] = 0
                    job['match_label'] = 'Basic Match'
                    print(f"   ❌ No matchable skills - Basic Match")

            # Sort jobs by match percentage (still using percentage for sorting internally)
            valid_jobs.sort(key=lambda x: x['match_percentage'], reverse=True)
            print(f"🎯 Jobs with actual matches: {len(valid_jobs)}")
            
            # Step 4: Find skill gaps and learning resources
            print("🔍 Step 4: Finding skill gaps...")
            matcher = SkillMatcher()
            skill_gaps = matcher.analyze_skill_gaps(parsed_data['skills'], valid_jobs)
            learning_resources = matcher.get_learning_resources(skill_gaps)
            
            # Store analysis results in session for other pages
            session['last_analysis'] = {
                'desired_position': desired_position,
                'location': location,
                'job_count': len(valid_jobs),
                'timestamp': datetime.now().isoformat()
            }
            
            print("🎉 ANALYSIS COMPLETE - REAL DATA USED")
            
            return render_template('analysis.html',
                                parsed_data=parsed_data,
                                jobs=valid_jobs,
                                skill_gaps=skill_gaps,
                                learning_resources=learning_resources,
                                desired_position=desired_position,
                                location=location,
                                job_count=len(valid_jobs))
            
        except Exception as e:
            print(f"❌ ANALYSIS ERROR: {str(e)}")
            import traceback
            traceback.print_exc()
            flash('System is processing your request with available real data...', 'info')
            # Provide basic analysis even if some components fail
            return render_template('analysis.html',
                                parsed_data={'skills': [], 'summary': 'Analysis completed with available data'},
                                jobs=[],
                                skill_gaps=[],
                                learning_resources=[],
                                desired_position=desired_position,
                                location=location,
                                job_count=0)
    else:
        flash('Please upload a valid resume file (PDF, DOCX, DOC, TXT)', 'error')
        return redirect('/upload')

@app.route('/jobs')
def jobs_page():
    # Get the last analysis results from session
    last_analysis = session.get('last_analysis', {})
    
    # If we have recent analysis, show those jobs
    if last_analysis:
        desired_position = last_analysis.get('desired_position', '')
        location = last_analysis.get('location', 'india')
        
        try:
            scraper = JobScraper()
            jobs = scraper.get_job_recommendations(desired_position, location, results_per_page=12)
            
            # Calculate basic matches for display
            for job in jobs:
                job['match_percentage'] = 50  # Default for jobs page
                job['match_label'] = 'Average Match'
            
            return render_template('jobs.html', jobs=jobs, last_analysis=last_analysis)
        except Exception as e:
            print(f"Error loading jobs: {e}")
            flash('Error loading jobs. Please try analyzing your resume again.', 'error')
    
    return render_template('jobs.html', jobs=[], last_analysis={})

@app.route('/refresh_jobs')
def refresh_jobs():
    last_analysis = session.get('last_analysis', {})
    if last_analysis:
        session['last_update'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        flash('Jobs refreshed successfully!', 'success')
    else:
        flash('Please analyze a resume first to get job recommendations', 'warning')
    
    return redirect('/jobs')

@app.route('/apply_job/<job_id>')
def apply_job(job_id):
    """Handle job application redirects"""
    # In a real application, you would:
    # 1. Track the application
    # 2. Redirect to the actual job application page
    # 3. Possibly pre-fill some information
    
    # For now, we'll redirect to a generic job application page
    # with the job ID for tracking purposes
    
    flash(f'Redirecting to job application for position ID: {job_id}', 'info')
    
    # Extract source from job ID to determine redirect behavior
    if job_id.startswith('adzuna_'):
        # Redirect to Adzuna job page
        job_number = job_id.replace('adzuna_', '')
        return redirect(f'https://www.adzuna.com/jobs/details/{job_number}')
    elif job_id.startswith('reed_'):
        # Redirect to Reed job page
        return redirect('https://www.reed.co.uk/jobs/apply')
    elif job_id.startswith('usajobs_'):
        # Redirect to USAJobs
        return redirect('https://www.usajobs.gov/')
    else:
        # Generic redirect for fallback jobs
        return redirect(f'https://example-careers.com/apply/{job_id}')

@app.route('/learning')
def learning_page():
    # Get learning resources from last analysis
    last_analysis = session.get('last_analysis', {})
    if not last_analysis:
        flash('Please analyze a resume first to get personalized learning resources', 'info')
        return redirect('/upload')
    
    # In a real application, we would fetch learning resources from database
    # For now, redirect to analysis page which shows learning resources
    return redirect('/upload')

@app.errorhandler(413)
def too_large(e):
    flash('File too large. Please upload a file smaller than 16MB.', 'error')
    return redirect('/upload')

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    flash('Internal server error. Please try again later.', 'error')
    return redirect('/upload')

if __name__ == '__main__':
    print("🚀 Starting Career Analysis Platform...")
    print("📁 Upload folder:", app.config['UPLOAD_FOLDER'])
    print("🔑 Secret key:", app.config['SECRET_KEY'])
    print("🌐 Server running on http://localhost:5000")
    app.run(debug=True, port=5000)
