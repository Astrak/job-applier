// Application constants
export const APP_NAME = 'Job Application Automation System';
export const APP_VERSION = '1.0.0';
export const APP_DESCRIPTION = 'Automate your job search with AI-powered tools';

// API constants
export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
export const API_TIMEOUT = 30000;
export const API_RETRY_ATTEMPTS = 3;
export const API_RETRY_DELAY = 1000;

// Pagination constants
export const DEFAULT_PAGE_SIZE = 20;
export const MAX_PAGE_SIZE = 100;
export const PAGE_SIZE_OPTIONS = [10, 20, 50, 100];

// Job board constants
export const JOB_BOARDS = {
  INDEED: 'indeed',
  LINKEDIN: 'linkedin',
  GLASSDOOR: 'glassdoor',
  STACKOVERFLOW: 'stackoverflow',
  MONSTER: 'monster',
  CAREERBUILDER: 'careerbuilder',
  SIMPLYHIRED: 'simplyhired',
  ZIPRECRUITER: 'ziprecruiter'
} as const;

export const JOB_BOARD_NAMES = {
  [JOB_BOARDS.INDEED]: 'Indeed',
  [JOB_BOARDS.LINKEDIN]: 'LinkedIn',
  [JOB_BOARDS.GLASSDOOR]: 'Glassdoor',
  [JOB_BOARDS.STACKOVERFLOW]: 'Stack Overflow',
  [JOB_BOARDS.MONSTER]: 'Monster',
  [JOB_BOARDS.CAREERBUILDER]: 'CareerBuilder',
  [JOB_BOARDS.SIMPLYHIRED]: 'SimplyHired',
  [JOB_BOARDS.ZIPRECRUITER]: 'ZipRecruiter'
} as const;

// Job status constants
export const JOB_STATUS = {
  ACTIVE: 'active',
  INACTIVE: 'inactive',
  EXPIRED: 'expired',
  FILLED: 'filled'
} as const;

// Application status constants
export const APPLICATION_STATUS = {
  DRAFT: 'draft',
  PENDING: 'pending',
  SUBMITTED: 'submitted',
  ACCEPTED: 'accepted',
  REJECTED: 'rejected',
  WITHDRAWN: 'withdrawn'
} as const;

export const APPLICATION_STATUS_COLORS = {
  [APPLICATION_STATUS.DRAFT]: 'default',
  [APPLICATION_STATUS.PENDING]: 'warning',
  [APPLICATION_STATUS.SUBMITTED]: 'info',
  [APPLICATION_STATUS.ACCEPTED]: 'success',
  [APPLICATION_STATUS.REJECTED]: 'error',
  [APPLICATION_STATUS.WITHDRAWN]: 'default'
} as const;

export const APPLICATION_STATUS_LABELS = {
  [APPLICATION_STATUS.DRAFT]: 'Draft',
  [APPLICATION_STATUS.PENDING]: 'Pending',
  [APPLICATION_STATUS.SUBMITTED]: 'Submitted',
  [APPLICATION_STATUS.ACCEPTED]: 'Accepted',
  [APPLICATION_STATUS.REJECTED]: 'Rejected',
  [APPLICATION_STATUS.WITHDRAWN]: 'Withdrawn'
} as const;

// Skill proficiency levels
export const SKILL_PROFICIENCY = {
  BEGINNER: 'beginner',
  INTERMEDIATE: 'intermediate',
  ADVANCED: 'advanced',
  EXPERT: 'expert'
} as const;

export const SKILL_PROFICIENCY_LABELS = {
  [SKILL_PROFICIENCY.BEGINNER]: 'Beginner (0-1 years)',
  [SKILL_PROFICIENCY.INTERMEDIATE]: 'Intermediate (1-3 years)',
  [SKILL_PROFICIENCY.ADVANCED]: 'Advanced (3-5 years)',
  [SKILL_PROFICIENCY.EXPERT]: 'Expert (5+ years)'
} as const;

export const SKILL_PROFICIENCY_COLORS = {
  [SKILL_PROFICIENCY.BEGINNER]: 'error',
  [SKILL_PROFICIENCY.INTERMEDIATE]: 'warning',
  [SKILL_PROFICIENCY.ADVANCED]: 'info',
  [SKILL_PROFICIENCY.EXPERT]: 'success'
} as const;

// Match score thresholds
export const MATCH_SCORE_THRESHOLDS = {
  EXCELLENT: 90,
  GOOD: 75,
  FAIR: 60,
  POOR: 40
} as const;

export const MATCH_SCORE_COLORS = {
  EXCELLENT: 'success',
  GOOD: 'info',
  FAIR: 'warning',
  POOR: 'error'
} as const;

// Scraping constants
export const SCRAPING_INTERVALS = {
  HOURLY: 1,
  DAILY: 24,
  WEEKLY: 168,
  CUSTOM: 0
} as const;

export const SCRAPING_STATUS = {
  IDLE: 'idle',
  RUNNING: 'running',
  COMPLETED: 'completed',
  FAILED: 'failed',
  PAUSED: 'paused'
} as const;

export const SCRAPING_STATUS_COLORS = {
  [SCRAPING_STATUS.IDLE]: 'default',
  [SCRAPING_STATUS.RUNNING]: 'info',
  [SCRAPING_STATUS.COMPLETED]: 'success',
  [SCRAPING_STATUS.FAILED]: 'error',
  [SCRAPING_STATUS.PAUSED]: 'warning'
} as const;

// Captcha types
export const CAPTCHA_TYPES = {
  RECAPTCHA: 'recaptcha',
  HCAPTCHA: 'hcaptcha',
  IMAGE: 'image',
  TEXT: 'text',
  AUDIO: 'audio'
} as const;

// AI service constants
export const AI_TONES = {
  PROFESSIONAL: 'professional',
  FRIENDLY: 'friendly',
  ENTHUSIASTIC: 'enthusiastic',
  CONFIDENT: 'confident',
  HUMBLE: 'humble'
} as const;

export const AI_TONE_LABELS = {
  [AI_TONES.PROFESSIONAL]: 'Professional',
  [AI_TONES.FRIENDLY]: 'Friendly',
  [AI_TONES.ENTHUSIASTIC]: 'Enthusiastic',
  [AI_TONES.CONFIDENT]: 'Confident',
  [AI_TONES.HUMBLE]: 'Humble'
} as const;

// Form field types
export const FORM_FIELD_TYPES = {
  TEXT: 'text',
  EMAIL: 'email',
  PHONE: 'phone',
  NUMBER: 'number',
  SELECT: 'select',
  CHECKBOX: 'checkbox',
  RADIO: 'radio',
  TEXTAREA: 'textarea',
  FILE: 'file',
  DATE: 'date',
  URL: 'url'
} as const;

// File upload constants
export const MAX_FILE_SIZE = 10 * 1024 * 1024; // 10MB
export const ALLOWED_FILE_TYPES = {
  RESUME: ['.pdf', '.doc', '.docx'],
  COVER_LETTER: ['.pdf', '.doc', '.docx', '.txt'],
  IMAGE: ['.jpg', '.jpeg', '.png', '.gif']
} as const;

// Notification constants
export const NOTIFICATION_TYPES = {
  SUCCESS: 'success',
  ERROR: 'error',
  WARNING: 'warning',
  INFO: 'info'
} as const;

export const NOTIFICATION_DURATION = {
  SHORT: 3000,
  MEDIUM: 5000,
  LONG: 8000
} as const;

// Theme constants
export const THEME_MODES = {
  LIGHT: 'light',
  DARK: 'dark',
  SYSTEM: 'system'
} as const;

export const THEME_COLORS = {
  PRIMARY: '#1976d2',
  SECONDARY: '#9c27b0',
  SUCCESS: '#2e7d32',
  WARNING: '#ed6c02',
  ERROR: '#d32f2f',
  INFO: '#0288d1'
} as const;

// Local storage keys
export const STORAGE_KEYS = {
  AUTH_TOKEN: 'auth_token',
  USER_PREFERENCES: 'user_preferences',
  THEME_MODE: 'theme_mode',
  SIDEBAR_COLLAPSED: 'sidebar_collapsed',
  RECENT_SEARCHES: 'recent_searches',
  FAVORITE_JOBS: 'favorite_jobs'
} as const;

// Route constants
export const ROUTES = {
  HOME: '/',
  DASHBOARD: '/dashboard',
  JOBS: '/jobs',
  APPLICATIONS: '/applications',
  SCRAPING: '/scraping',
  SETTINGS: '/settings',
  LOGIN: '/login',
  REGISTER: '/register',
  PROFILE: '/profile'
} as const;

// Error messages
export const ERROR_MESSAGES = {
  NETWORK_ERROR: 'Network error. Please check your connection.',
  UNAUTHORIZED: 'You are not authorized to perform this action.',
  FORBIDDEN: 'Access forbidden.',
  NOT_FOUND: 'The requested resource was not found.',
  SERVER_ERROR: 'Internal server error. Please try again later.',
  VALIDATION_ERROR: 'Please check your input and try again.',
  TIMEOUT_ERROR: 'Request timed out. Please try again.',
  UNKNOWN_ERROR: 'An unknown error occurred. Please try again.'
} as const;

// Success messages
export const SUCCESS_MESSAGES = {
  JOB_APPLIED: 'Job application submitted successfully!',
  JOB_SAVED: 'Job saved to favorites!',
  SETTINGS_UPDATED: 'Settings updated successfully!',
  PROFILE_UPDATED: 'Profile updated successfully!',
  SCRAPING_STARTED: 'Job scraping started successfully!',
  SCRAPING_STOPPED: 'Job scraping stopped successfully!',
  COVER_LETTER_GENERATED: 'Cover letter generated successfully!',
  APPLICATION_CREATED: 'Application created successfully!',
  APPLICATION_UPDATED: 'Application updated successfully!',
  APPLICATION_DELETED: 'Application deleted successfully!'
} as const;

// Validation constants
export const VALIDATION_RULES = {
  MIN_PASSWORD_LENGTH: 8,
  MAX_PASSWORD_LENGTH: 128,
  MIN_NAME_LENGTH: 2,
  MAX_NAME_LENGTH: 100,
  MAX_DESCRIPTION_LENGTH: 1000,
  MAX_NOTES_LENGTH: 500,
  MAX_SKILL_NAME_LENGTH: 50,
  MAX_SKILLS_COUNT: 20
} as const;

// Date formats
export const DATE_FORMATS = {
  DISPLAY: 'MMM dd, yyyy',
  DISPLAY_WITH_TIME: 'MMM dd, yyyy HH:mm',
  API: 'yyyy-MM-dd',
  API_WITH_TIME: "yyyy-MM-dd'T'HH:mm:ss",
  RELATIVE: 'relative'
} as const;

// Currency constants
export const CURRENCIES = {
  USD: 'USD',
  EUR: 'EUR',
  GBP: 'GBP',
  CAD: 'CAD',
  AUD: 'AUD',
  JPY: 'JPY'
} as const;

export const CURRENCY_SYMBOLS = {
  [CURRENCIES.USD]: '$',
  [CURRENCIES.EUR]: '€',
  [CURRENCIES.GBP]: '£',
  [CURRENCIES.CAD]: 'C$',
  [CURRENCIES.AUD]: 'A$',
  [CURRENCIES.JPY]: '¥'
} as const;

// Industry constants
export const INDUSTRIES = {
  TECHNOLOGY: 'technology',
  HEALTHCARE: 'healthcare',
  FINANCE: 'finance',
  EDUCATION: 'education',
  MANUFACTURING: 'manufacturing',
  RETAIL: 'retail',
  CONSULTING: 'consulting',
  MEDIA: 'media',
  NON_PROFIT: 'non_profit',
  GOVERNMENT: 'government',
  OTHER: 'other'
} as const;

export const INDUSTRY_LABELS = {
  [INDUSTRIES.TECHNOLOGY]: 'Technology',
  [INDUSTRIES.HEALTHCARE]: 'Healthcare',
  [INDUSTRIES.FINANCE]: 'Finance',
  [INDUSTRIES.EDUCATION]: 'Education',
  [INDUSTRIES.MANUFACTURING]: 'Manufacturing',
  [INDUSTRIES.RETAIL]: 'Retail',
  [INDUSTRIES.CONSULTING]: 'Consulting',
  [INDUSTRIES.MEDIA]: 'Media',
  [INDUSTRIES.NON_PROFIT]: 'Non-Profit',
  [INDUSTRIES.GOVERNMENT]: 'Government',
  [INDUSTRIES.OTHER]: 'Other'
} as const;

// Experience levels
export const EXPERIENCE_LEVELS = {
  ENTRY: 'entry',
  JUNIOR: 'junior',
  MID: 'mid',
  SENIOR: 'senior',
  LEAD: 'lead',
  MANAGER: 'manager',
  DIRECTOR: 'director',
  EXECUTIVE: 'executive'
} as const;

export const EXPERIENCE_LEVEL_LABELS = {
  [EXPERIENCE_LEVELS.ENTRY]: 'Entry Level (0-1 years)',
  [EXPERIENCE_LEVELS.JUNIOR]: 'Junior (1-3 years)',
  [EXPERIENCE_LEVELS.MID]: 'Mid Level (3-5 years)',
  [EXPERIENCE_LEVELS.SENIOR]: 'Senior (5-8 years)',
  [EXPERIENCE_LEVELS.LEAD]: 'Lead (8-10 years)',
  [EXPERIENCE_LEVELS.MANAGER]: 'Manager (10+ years)',
  [EXPERIENCE_LEVELS.DIRECTOR]: 'Director (15+ years)',
  [EXPERIENCE_LEVELS.EXECUTIVE]: 'Executive (20+ years)'
} as const;

// Job types
export const JOB_TYPES = {
  FULL_TIME: 'full_time',
  PART_TIME: 'part_time',
  CONTRACT: 'contract',
  TEMPORARY: 'temporary',
  INTERNSHIP: 'internship',
  FREELANCE: 'freelance'
} as const;

export const JOB_TYPE_LABELS = {
  [JOB_TYPES.FULL_TIME]: 'Full Time',
  [JOB_TYPES.PART_TIME]: 'Part Time',
  [JOB_TYPES.CONTRACT]: 'Contract',
  [JOB_TYPES.TEMPORARY]: 'Temporary',
  [JOB_TYPES.INTERNSHIP]: 'Internship',
  [JOB_TYPES.FREELANCE]: 'Freelance'
} as const;
