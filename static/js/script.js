// File upload handling with drag & drop
document.addEventListener('DOMContentLoaded', function() {
    initializeFileUpload();
    initializeAutoRefresh();
});

function initializeFileUpload() {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const resumeFile = document.getElementById('resumeFile');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const fileName = document.getElementById('fileName');
    const uploadText = document.getElementById('uploadText');
    const uploadIcon = document.getElementById('uploadIcon');

    if (!uploadArea) return;

    // Handle click on upload area
    uploadArea.addEventListener('click', function() {
        if (fileInput) {
            fileInput.click();
        }
    });

    // Handle file selection
    if (fileInput) {
        fileInput.addEventListener('change', function(e) {
            if (e.target.files.length > 0) {
                handleFileSelection(e.target.files[0]);
            }
        });
    }

    // Drag and drop functionality
    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', function() {
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        const files = e.dataTransfer.files;
        if (files.length > 0 && isValidFile(files[0])) {
            handleFileSelection(files[0]);
        } else {
            showError('Please upload a valid PDF, DOCX, DOC, or TXT file.');
        }
    });

    function isValidFile(file) {
        const allowedTypes = [
            'application/pdf', 
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 
            'application/msword',
            'text/plain'
        ];
        return allowedTypes.includes(file.type) || file.name.match(/\.(pdf|docx|doc|txt)$/i);
    }

    function handleFileSelection(file) {
        if (!isValidFile(file)) {
            showError('Please upload a valid PDF, DOCX, DOC, or TXT file.');
            return;
        }

        // Update UI
        if (fileName) {
            fileName.textContent = 'Selected: ' + file.name;
            fileName.className = 'mt-3 text-success fw-semibold';
        }
        if (uploadText) uploadText.textContent = 'Ready to analyze!';
        if (uploadIcon) uploadIcon.className = 'fas fa-check-circle text-success fa-3x';
        if (analyzeBtn) analyzeBtn.disabled = false;

        // Set the file for form submission
        if (resumeFile) {
            const dataTransfer = new DataTransfer();
            dataTransfer.items.add(file);
            resumeFile.files = dataTransfer.files;
        }
    }

    function showError(message) {
        if (fileName) {
            fileName.textContent = message;
            fileName.className = 'mt-3 text-danger fw-semibold';
        }
        if (uploadIcon) uploadIcon.className = 'fas fa-exclamation-circle text-danger fa-3x';
        if (analyzeBtn) analyzeBtn.disabled = true;
    }

    // Form submission handling
    const uploadForm = document.getElementById('uploadForm');
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            if (!resumeFile || !resumeFile.files.length) {
                e.preventDefault();
                showError('Please select a resume file first.');
                return;
            }

            // Show loading state
            if (analyzeBtn) {
                analyzeBtn.disabled = true;
                analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';
            }
        });
    }
}

function initializeAutoRefresh() {
    // Auto-refresh jobs every 30 minutes
    const refreshJobs = document.getElementById('refreshJobs');
    if (refreshJobs) {
        setInterval(function() {
            if (document.visibilityState === 'visible') {
                refreshJobs.click();
            }
        }, 30 * 60 * 1000);
    }

    // Update last update time every minute
    updateLastUpdateTime();
    setInterval(updateLastUpdateTime, 60000);
}

function updateLastUpdateTime() {
    const elements = document.querySelectorAll('.last-update');
    const now = new Date();
    const options = { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric',
        hour: '2-digit', 
        minute: '2-digit'
    };
    
    elements.forEach(function(el) {
        el.textContent = now.toLocaleDateString('en-US', options);
    });
}