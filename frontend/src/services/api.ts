import axios, { AxiosResponse, AxiosError } from 'axios';

// API base configuration
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for adding auth tokens
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response: AxiosResponse) => response,
  (error: AxiosError) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      localStorage.removeItem('auth_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Types for API responses
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  size: number;
  pages: number;
}

export interface SuccessResponse<T = any> {
  success: boolean;
  message: string;
  data?: T;
}

export interface ErrorResponse {
  success: boolean;
  error: string;
  details?: string;
}

// Job types
export interface Job {
  id: string;
  job_board: string;
  job_id: string;
  title: string;
  company: string;
  location: string;
  remote: boolean;
  salary_min?: number;
  salary_max?: number;
  salary_currency?: string;
  description: string;
  requirements: string[];
  benefits: string[];
  application_url: string;
  company_website?: string;
  posted_date: string;
  scraped_at: string;
  is_active: boolean;
  match_score: number;
  matched_skills: string[];
}

export interface JobFilters {
  search?: string;
  location?: string;
  remote?: boolean;
  salary_min?: number;
  salary_max?: number;
  job_board?: string;
  page?: number;
  size?: number;
}

// Application types
export interface Application {
  id: string;
  user_id: string;
  job_id: string;
  status: 'draft' | 'pending' | 'submitted' | 'accepted' | 'rejected';
  applied_at: string;
  cover_letter?: string;
  cover_letter_pdf_path?: string;
  application_form_data?: any;
  notes?: string;
  job?: Job;
}

export interface ApplicationCreate {
  user_id: string;
  job_id: string;
  cover_letter?: string;
  notes?: string;
}

// User types
export interface User {
  id: string;
  email: string;
  name: string;
  location: string;
  remote_preference: boolean;
  resume_path?: string;
  cover_letter_template?: string;
  created_at: string;
  updated_at: string;
  skills: UserSkill[];
}

export interface UserSkill {
  id: string;
  user_id: string;
  skill_name: string;
  proficiency_level: 'beginner' | 'intermediate' | 'advanced' | 'expert';
  years_experience: number;
}

// Scraping types
export interface ScrapingStatus {
  is_running: boolean;
  last_run?: string;
  next_run?: string;
  current_job?: string;
  total_jobs_scraped: number;
  errors: string[];
}

export interface ScrapingLog {
  id: string;
  job_board: string;
  started_at: string;
  completed_at?: string;
  jobs_found: number;
  jobs_added: number;
  errors: string[];
  status: 'running' | 'completed' | 'failed';
}

export interface CaptchaLog {
  id: string;
  job_board: string;
  captcha_type: string;
  solved_at: string;
  solving_time_seconds: number;
  success: boolean;
  error_message?: string;
}

// AI types
export interface CoverLetterRequest {
  job_title: string;
  company_name: string;
  job_description: string;
  user_skills: string[];
  user_experience: string;
  tone?: 'professional' | 'friendly' | 'enthusiastic';
}

export interface CoverLetterResponse {
  cover_letter: string;
  confidence_score: number;
  suggestions: string[];
}

export interface FormAnalysisRequest {
  form_url: string;
  job_title: string;
  company_name: string;
}

export interface FormAnalysisResponse {
  form_fields: any[];
  required_fields: string[];
  optional_fields: string[];
  file_upload_fields: string[];
  confidence: number;
  warnings: string[];
}

// API methods
export const jobsApi = {
  // Get paginated jobs with filters
  getJobs: async (filters: JobFilters = {}): Promise<PaginatedResponse<Job>> => {
    const response = await api.get('/jobs/', { params: filters });
    return response.data;
  },

  // Get single job by ID
  getJob: async (id: string): Promise<Job> => {
    const response = await api.get(`/jobs/${id}`);
    return response.data;
  },

  // Create new job
  createJob: async (job: Partial<Job>): Promise<Job> => {
    const response = await api.post('/jobs/', job);
    return response.data;
  },

  // Update job
  updateJob: async (id: string, job: Partial<Job>): Promise<Job> => {
    const response = await api.put(`/jobs/${id}`, job);
    return response.data;
  },

  // Delete job
  deleteJob: async (id: string): Promise<SuccessResponse> => {
    const response = await api.delete(`/jobs/${id}`);
    return response.data;
  },

  // Match job to user
  matchJob: async (jobId: string, userId: string): Promise<{ match_score: number; matched_skills: string[] }> => {
    const response = await api.post(`/jobs/match`, { job_id: jobId, user_id: userId });
    return response.data;
  },

  // Get job recommendations for user
  getRecommendations: async (userId: string, limit: number = 10): Promise<Job[]> => {
    const response = await api.get(`/jobs/recommendations/${userId}`, { params: { limit } });
    return response.data;
  },

  // Get job statistics
  getStats: async (): Promise<any> => {
    const response = await api.get('/jobs/stats/overview');
    return response.data;
  },
};

export const applicationsApi = {
  // Get paginated applications with filters
  getApplications: async (filters: any = {}): Promise<PaginatedResponse<Application>> => {
    const response = await api.get('/applications/', { params: filters });
    return response.data;
  },

  // Get single application by ID
  getApplication: async (id: string): Promise<Application> => {
    const response = await api.get(`/applications/${id}`);
    return response.data;
  },

  // Create new application
  createApplication: async (application: ApplicationCreate): Promise<Application> => {
    const response = await api.post('/applications/', application);
    return response.data;
  },

  // Update application
  updateApplication: async (id: string, application: Partial<Application>): Promise<Application> => {
    const response = await api.put(`/applications/${id}`, application);
    return response.data;
  },

  // Delete application
  deleteApplication: async (id: string): Promise<SuccessResponse> => {
    const response = await api.delete(`/applications/${id}`);
    return response.data;
  },

  // Submit application
  submitApplication: async (id: string): Promise<SuccessResponse> => {
    const response = await api.post(`/applications/${id}/submit`);
    return response.data;
  },

  // Generate cover letter
  generateCoverLetter: async (id: string, request: CoverLetterRequest): Promise<CoverLetterResponse> => {
    const response = await api.post(`/applications/${id}/cover-letter/generate`, request);
    return response.data;
  },

  // Upload cover letter
  uploadCoverLetter: async (id: string, file: File): Promise<SuccessResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await api.post(`/applications/${id}/cover-letter/upload`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },

  // Get application statistics
  getStats: async (): Promise<any> => {
    const response = await api.get('/applications/stats/overview');
    return response.data;
  },
};

export const scrapingApi = {
  // Start scraping
  startScraping: async (jobBoards: string[] = [], force: boolean = false): Promise<SuccessResponse> => {
    const response = await api.post('/scraping/start', { job_boards: jobBoards, force });
    return response.data;
  },

  // Get scraping status
  getStatus: async (): Promise<ScrapingStatus> => {
    const response = await api.get('/scraping/status');
    return response.data;
  },

  // Get scraping logs
  getLogs: async (limit: number = 50): Promise<ScrapingLog[]> => {
    const response = await api.get('/scraping/logs', { params: { limit } });
    return response.data;
  },

  // Get captcha logs
  getCaptchaLogs: async (limit: number = 50): Promise<CaptchaLog[]> => {
    const response = await api.get('/scraping/captcha-logs', { params: { limit } });
    return response.data;
  },

  // Update scraping schedule
  updateSchedule: async (intervalHours: number): Promise<SuccessResponse> => {
    const response = await api.post('/scraping/schedule/update', { interval_hours: intervalHours });
    return response.data;
  },

  // Stop scraping
  stopScraping: async (): Promise<SuccessResponse> => {
    const response = await api.post('/scraping/stop');
    return response.data;
  },

  // Get scraping statistics
  getStats: async (): Promise<any> => {
    const response = await api.get('/scraping/stats/overview');
    return response.data;
  },
};

export const aiApi = {
  // Generate cover letter
  generateCoverLetter: async (request: CoverLetterRequest): Promise<CoverLetterResponse> => {
    const response = await api.post('/ai/cover-letter/generate', request);
    return response.data;
  },

  // Improve cover letter
  improveCoverLetter: async (coverLetter: string, improvements: string[]): Promise<CoverLetterResponse> => {
    const response = await api.post('/ai/cover-letter/improve', { cover_letter: coverLetter, improvements });
    return response.data;
  },

  // Analyze form
  analyzeForm: async (request: FormAnalysisRequest): Promise<FormAnalysisResponse> => {
    const response = await api.post('/ai/form/analyze', request);
    return response.data;
  },

  // Preview form filling
  previewFormFilling: async (formUrl: string, userData: any): Promise<any> => {
    const response = await api.post('/ai/form/fill-preview', { form_url: formUrl, user_data: userData });
    return response.data;
  },

  // Analyze resume
  analyzeResume: async (resumeText: string, jobDescription: string): Promise<any> => {
    const response = await api.post('/ai/resume/analyze', { resume_text: resumeText, job_description: jobDescription });
    return response.data;
  },

  // Optimize resume
  optimizeResume: async (resumeText: string, jobDescription: string): Promise<any> => {
    const response = await api.post('/ai/resume/optimize', { resume_text: resumeText, job_description: jobDescription });
    return response.data;
  },

  // Get keyword suggestions
  getKeywordSuggestions: async (jobTitle: string, industry: string): Promise<string[]> => {
    const response = await api.get('/ai/suggestions/keywords', { params: { job_title: jobTitle, industry } });
    return response.data.keywords;
  },

  // Generate interview prep
  generateInterviewPrep: async (jobTitle: string, companyName: string, jobDescription: string): Promise<any> => {
    const response = await api.post('/ai/interview/prep', { job_title: jobTitle, company_name: companyName, job_description: jobDescription });
    return response.data;
  },
};

export const usersApi = {
  // Get current user
  getCurrentUser: async (): Promise<User> => {
    const response = await api.get('/users/me');
    return response.data;
  },

  // Update user
  updateUser: async (user: Partial<User>): Promise<User> => {
    const response = await api.put('/users/me', user);
    return response.data;
  },

  // Update user skills
  updateSkills: async (skills: UserSkill[]): Promise<User> => {
    const response = await api.put('/users/me/skills', { skills });
    return response.data;
  },
};

// Health check
export const healthCheck = async (): Promise<boolean> => {
  try {
    await api.get('/health');
    return true;
  } catch {
    return false;
  }
};

export default api;
