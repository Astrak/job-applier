import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Chip,
  Pagination,
  CardActions,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextareaAutosize,
  FormControlLabel,
  Checkbox,
  Alert,
  Skeleton,
} from '@mui/material';
import {
  Work as WorkIcon,
  LocationOn as LocationIcon,
  Business as BusinessIcon,
  Schedule as ScheduleIcon,
  FilterList as FilterIcon,
  Search as SearchIcon,
  Apply as ApplyIcon,
  Visibility as ViewIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';

// Mock data - replace with actual API calls
const mockJobs = [
  {
    id: 1,
    title: 'Senior Software Engineer',
    company: 'Tech Corp',
    location: 'San Francisco, CA',
    remote: true,
    salary_min: 120000,
    salary_max: 180000,
    salary_currency: 'USD',
    description: 'We are looking for a senior software engineer to join our team...',
    requirements: '5+ years of experience with Python, JavaScript, React...',
    match_score: 92,
    job_board: 'LinkedIn',
    posted_date: '2024-01-15',
    application_url: 'https://example.com/apply',
  },
  {
    id: 2,
    title: 'Full Stack Developer',
    company: 'Startup Inc',
    location: 'Remote',
    remote: true,
    salary_min: 80000,
    salary_max: 120000,
    salary_currency: 'USD',
    description: 'Join our fast-growing startup as a full stack developer...',
    requirements: '3+ years of experience with Node.js, React, MongoDB...',
    match_score: 87,
    job_board: 'Indeed',
    posted_date: '2024-01-14',
    application_url: 'https://example.com/apply',
  },
  {
    id: 3,
    title: 'DevOps Engineer',
    company: 'Enterprise Ltd',
    location: 'New York, NY',
    remote: false,
    salary_min: 100000,
    salary_max: 150000,
    salary_currency: 'USD',
    description: 'We need a DevOps engineer to help us scale our infrastructure...',
    requirements: 'Experience with AWS, Docker, Kubernetes, CI/CD...',
    match_score: 76,
    job_board: 'Glassdoor',
    posted_date: '2024-01-13',
    application_url: 'https://example.com/apply',
  },
];

const JobCard: React.FC<{
  job: any;
  onApply: (job: any) => void;
  onView: (job: any) => void;
}> = ({ job, onApply, onView }) => (
  <motion.div
    initial={{ opacity: 0, y: 20 }}
    animate={{ opacity: 1, y: 0 }}
    transition={{ duration: 0.3 }}
    whileHover={{ y: -5 }}
  >
    <Card sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
      <CardContent sx={{ flexGrow: 1 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 2 }}>
          <Box>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
              {job.title}
            </Typography>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
              <BusinessIcon fontSize="small" color="action" />
              <Typography variant="body2" color="text.secondary">
                {job.company}
              </Typography>
            </Box>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
              <LocationIcon fontSize="small" color="action" />
              <Typography variant="body2" color="text.secondary">
                {job.location}
              </Typography>
              {job.remote && (
                <Chip label="Remote" size="small" variant="outlined" color="primary" />
              )}
            </Box>
          </Box>
          <Chip
            label={`${job.match_score}% match`}
            color={job.match_score >= 80 ? 'success' : job.match_score >= 60 ? 'warning' : 'default'}
            size="small"
          />
        </Box>

        {job.salary_min && job.salary_max && (
          <Box sx={{ mb: 2 }}>
            <Typography variant="body2" color="text.secondary">
              Salary: ${job.salary_min.toLocaleString()} - ${job.salary_max.toLocaleString()} {job.salary_currency}
            </Typography>
          </Box>
        )}

        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
          {job.description.substring(0, 150)}...
        </Typography>

        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
          <ScheduleIcon fontSize="small" color="action" />
          <Typography variant="caption" color="text.secondary">
            Posted: {new Date(job.posted_date).toLocaleDateString()}
          </Typography>
          <Chip label={job.job_board} size="small" variant="outlined" />
        </Box>
      </CardContent>

      <CardActions sx={{ p: 2, pt: 0 }}>
        <Button
          variant="outlined"
          size="small"
          startIcon={<ViewIcon />}
          onClick={() => onView(job)}
          sx={{ mr: 1 }}
        >
          View Details
        </Button>
        <Button
          variant="contained"
          size="small"
          startIcon={<ApplyIcon />}
          onClick={() => onApply(job)}
          sx={{ ml: 'auto' }}
        >
          Apply Now
        </Button>
      </CardActions>
    </Card>
  </motion.div>
);

const Jobs: React.FC = () => {
  const [filters, setFilters] = useState({
    search: '',
    location: '',
    remote: 'all',
    minSalary: '',
    maxSalary: '',
    jobBoard: 'all',
  });
  const [page, setPage] = useState(1);
  const [selectedJob, setSelectedJob] = useState<any>(null);
  const [applyDialogOpen, setApplyDialogOpen] = useState(false);
  const [coverLetter, setCoverLetter] = useState('');
  const [useAIGenerated, setUseAIGenerated] = useState(true);

  const queryClient = useQueryClient();

  // Mock query - replace with actual API call
  const { data: jobs, isLoading } = useQuery(['jobs', filters, page], () => {
    // Simulate API delay
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve(mockJobs);
      }, 1000);
  });

  const applyMutation = useMutation(
    async (applicationData: any) => {
      // Mock API call - replace with actual
      console.log('Applying to job:', applicationData);
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 2000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Application submitted successfully!');
        setApplyDialogOpen(false);
        setSelectedJob(null);
        setCoverLetter('');
        queryClient.invalidateQueries(['applications']);
      },
      onError: (error) => {
        toast.error('Failed to submit application');
      },
    }
  );

  const handleApply = (job: any) => {
    setSelectedJob(job);
    setApplyDialogOpen(true);
  };

  const handleView = (job: any) => {
    setSelectedJob(job);
    // Navigate to job details or open modal
  };

  const handleSubmitApplication = () => {
    if (!selectedJob) return;

    const applicationData = {
      job_id: selectedJob.id,
      cover_letter: coverLetter,
      use_ai_generated: useAIGenerated,
    };

    applyMutation.mutate(applicationData);
  };

  const generateAICoverLetter = async () => {
    // Mock AI cover letter generation
    toast.loading('Generating cover letter...');
    
    setTimeout(() => {
      const aiCoverLetter = `Dear Hiring Manager at ${selectedJob.company},

I am writing to express my strong interest in the ${selectedJob.title} position. With my background in software development and passion for innovation, I believe I would be a valuable addition to your team.

My experience aligns well with the requirements you've outlined, and I am particularly excited about the opportunity to contribute to ${selectedJob.company}'s continued success.

I would welcome the opportunity to discuss how my skills and experience would benefit your team.

Sincerely,
[Your Name]`;

      setCoverLetter(aiCoverLetter);
      toast.dismiss();
      toast.success('Cover letter generated!');
    }, 2000);
  };

  const filteredJobs = jobs?.filter((job: any) => {
    if (filters.search && !job.title.toLowerCase().includes(filters.search.toLowerCase())) return false;
    if (filters.location && !job.location.toLowerCase().includes(filters.location.toLowerCase())) return false;
    if (filters.remote !== 'all') {
      if (filters.remote === 'remote' && !job.remote) return false;
      if (filters.remote === 'onsite' && job.remote) return false;
    }
    if (filters.jobBoard !== 'all' && job.job_board !== filters.jobBoard) return false;
    return true;
  }) || [];

  return (
    <Box>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
          Job Opportunities
        </Typography>
      </motion.div>

      {/* Filters */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.1 }}
      >
        <Card sx={{ mb: 4 }}>
          <CardContent>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <FilterIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Filters</Typography>
            </Box>
            
            <Grid container spacing={2}>
              <Grid item xs={12} md={3}>
                <TextField
                  fullWidth
                  label="Search jobs"
                  value={filters.search}
                  onChange={(e) => setFilters({ ...filters, search: e.target.value })}
                  InputProps={{
                    startAdornment: <SearchIcon sx={{ mr: 1, color: 'action.active' }} />,
                  }}
                />
              </Grid>
              <Grid item xs={12} md={3}>
                <TextField
                  fullWidth
                  label="Location"
                  value={filters.location}
                  onChange={(e) => setFilters({ ...filters, location: e.target.value })}
                />
              </Grid>
              <Grid item xs={12} md={2}>
                <FormControl fullWidth>
                  <InputLabel>Remote</InputLabel>
                  <Select
                    value={filters.remote}
                    label="Remote"
                    onChange={(e) => setFilters({ ...filters, remote: e.target.value })}
                  >
                    <MenuItem value="all">All</MenuItem>
                    <MenuItem value="remote">Remote Only</MenuItem>
                    <MenuItem value="onsite">On-site Only</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} md={2}>
                <FormControl fullWidth>
                  <InputLabel>Job Board</InputLabel>
                  <Select
                    value={filters.jobBoard}
                    label="Job Board"
                    onChange={(e) => setFilters({ ...filters, jobBoard: e.target.value })}
                  >
                    <MenuItem value="all">All</MenuItem>
                    <MenuItem value="LinkedIn">LinkedIn</MenuItem>
                    <MenuItem value="Indeed">Indeed</MenuItem>
                    <MenuItem value="Glassdoor">Glassdoor</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} md={2}>
                <Button
                  fullWidth
                  variant="outlined"
                  onClick={() => setFilters({
                    search: '',
                    location: '',
                    remote: 'all',
                    minSalary: '',
                    maxSalary: '',
                    jobBoard: 'all',
                  })}
                >
                  Clear
                </Button>
              </Grid>
            </Grid>
          </CardContent>
        </Card>
      </motion.div>

      {/* Job Results */}
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
          <Typography variant="h6">
            {filteredJobs.length} jobs found
          </Typography>
          <Box sx={{ display: 'flex', gap: 1 }}>
            <Button variant="outlined" size="small">
              Sort by Match
            </Button>
            <Button variant="outlined" size="small">
              Sort by Date
            </Button>
          </Box>
        </Box>

        {isLoading ? (
          <Grid container spacing={3}>
            {[1, 2, 3, 4, 5, 6].map((item) => (
              <Grid item xs={12} md={6} lg={4} key={item}>
                <Card sx={{ height: '100%' }}>
                  <CardContent>
                    <Skeleton variant="text" width="80%" height={32} />
                    <Skeleton variant="text" width="60%" height={24} />
                    <Skeleton variant="text" width="40%" height={24} />
                    <Skeleton variant="text" width="100%" height={60} />
                    <Skeleton variant="rectangular" width="100%" height={40} />
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        ) : (
          <Grid container spacing={3}>
            {filteredJobs.map((job: any) => (
              <Grid item xs={12} md={6} lg={4} key={job.id}>
                <JobCard
                  job={job}
                  onApply={handleApply}
                  onView={handleView}
                />
              </Grid>
            ))}
          </Grid>
        )}

        {filteredJobs.length === 0 && !isLoading && (
          <Box sx={{ textAlign: 'center', py: 8 }}>
            <Typography variant="h6" color="text.secondary" gutterBottom>
              No jobs found
            </Typography>
            <Typography variant="body2" color="text.secondary">
              Try adjusting your filters or search terms
            </Typography>
          </Box>
        )}
      </Box>

      {/* Pagination */}
      {filteredJobs.length > 0 && (
        <Box sx={{ display: 'flex', justifyContent: 'center' }}>
          <Pagination
            count={10}
            page={page}
            onChange={(e, value) => setPage(value)}
            color="primary"
          />
        </Box>
      )}

      {/* Apply Dialog */}
      <Dialog
        open={applyDialogOpen}
        onClose={() => setApplyDialogOpen(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          Apply to {selectedJob?.title} at {selectedJob?.company}
        </DialogTitle>
        <DialogContent>
          <Box sx={{ mb: 3 }}>
            <Alert severity="info" sx={{ mb: 2 }}>
              This will automatically fill out the application form and submit your application.
            </Alert>
            
            <FormControlLabel
              control={
                <Checkbox
                  checked={useAIGenerated}
                  onChange={(e) => setUseAIGenerated(e.target.checked)}
                />
              }
              label="Use AI-generated cover letter"
            />
            
            {useAIGenerated && (
              <Button
                variant="outlined"
                onClick={generateAICoverLetter}
                sx={{ ml: 2 }}
              >
                Generate Cover Letter
              </Button>
            )}
          </Box>

          <Typography variant="subtitle2" gutterBottom>
            Cover Letter
          </Typography>
          <TextareaAutosize
            minRows={6}
            placeholder="Your cover letter..."
            value={coverLetter}
            onChange={(e) => setCoverLetter(e.target.value)}
            style={{
              width: '100%',
              padding: '12px',
              border: '1px solid #ccc',
              borderRadius: '4px',
              fontFamily: 'inherit',
              fontSize: '14px',
            }}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setApplyDialogOpen(false)}>
            Cancel
          </Button>
          <Button
            onClick={handleSubmitApplication}
            variant="contained"
            disabled={applyMutation.isLoading}
          >
            {applyMutation.isLoading ? 'Submitting...' : 'Submit Application'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Jobs;
