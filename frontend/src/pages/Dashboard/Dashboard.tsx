import React from 'react';
import {
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  Button,
  Chip,
  LinearProgress,
  Avatar,
} from '@mui/material';
import {
  Work as WorkIcon,
  Assignment as AssignmentIcon,
  TrendingUp as TrendingUpIcon,
  Schedule as ScheduleIcon,
  CheckCircle as CheckCircleIcon,
  Pending as PendingIcon,
  Error as ErrorIcon,
} from '@mui/icons-material';
import { useQuery } from 'react-query';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

// Mock data - replace with actual API calls
const mockStats = {
  totalJobs: 1247,
  newJobs: 23,
  totalApplications: 89,
  pendingApplications: 12,
  submittedApplications: 67,
  acceptedApplications: 8,
  rejectedApplications: 2,
  scrapingStatus: 'running',
  nextScraping: '2 hours',
  matchRate: 78,
};

const mockRecentJobs = [
  {
    id: 1,
    title: 'Senior Software Engineer',
    company: 'Tech Corp',
    location: 'San Francisco, CA',
    matchScore: 92,
    remote: true,
  },
  {
    id: 2,
    title: 'Full Stack Developer',
    company: 'Startup Inc',
    location: 'Remote',
    matchScore: 87,
    remote: true,
  },
  {
    id: 3,
    title: 'DevOps Engineer',
    company: 'Enterprise Ltd',
    location: 'New York, NY',
    matchScore: 76,
    remote: false,
  },
];

const mockChartData = [
  { name: 'Mon', applications: 4 },
  { name: 'Tue', applications: 3 },
  { name: 'Wed', applications: 7 },
  { name: 'Thu', applications: 2 },
  { name: 'Fri', applications: 5 },
  { name: 'Sat', applications: 1 },
  { name: 'Sun', applications: 0 },
];

const Dashboard: React.FC = () => {
  const navigate = useNavigate();

  const StatCard: React.FC<{
    title: string;
    value: string | number;
    icon: React.ReactNode;
    color: string;
    subtitle?: string;
  }> = ({ title, value, icon, color, subtitle }) => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <Card sx={{ height: '100%' }}>
        <CardContent>
          <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
            <Avatar sx={{ bgcolor: color, mr: 2 }}>
              {icon}
            </Avatar>
            <Box>
              <Typography variant="h4" component="div" sx={{ fontWeight: 'bold' }}>
                {value}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                {title}
              </Typography>
            </Box>
          </Box>
          {subtitle && (
            <Typography variant="caption" color="text.secondary">
              {subtitle}
            </Typography>
          )}
        </CardContent>
      </Card>
    </motion.div>
  );

  const QuickActionCard: React.FC<{
    title: string;
    description: string;
    action: string;
    onClick: () => void;
    color: string;
  }> = ({ title, description, action, onClick, color }) => (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.3 }}
      whileHover={{ scale: 1.02 }}
    >
      <Card sx={{ height: '100%', cursor: 'pointer' }} onClick={onClick}>
        <CardContent>
          <Typography variant="h6" gutterBottom sx={{ color }}>
            {title}
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
            {description}
          </Typography>
          <Button variant="contained" size="small" sx={{ bgcolor: color }}>
            {action}
          </Button>
        </CardContent>
      </Card>
    </motion.div>
  );

  return (
    <Box>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
          Dashboard
        </Typography>
      </motion.div>

      {/* Stats Grid */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Jobs"
            value={mockStats.totalJobs}
            icon={<WorkIcon />}
            color="#1976d2"
            subtitle={`${mockStats.newJobs} new today`}
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Applications"
            value={mockStats.totalApplications}
            icon={<AssignmentIcon />}
            color="#dc004e"
            subtitle={`${mockStats.pendingApplications} pending`}
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Match Rate"
            value={`${mockStats.matchRate}%`}
            icon={<TrendingUpIcon />}
            color="#2e7d32"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Next Scraping"
            value={mockStats.nextScraping}
            icon={<ScheduleIcon />}
            color="#ed6c02"
            subtitle={mockStats.scrapingStatus}
          />
        </Grid>
      </Grid>

      {/* Main Content Grid */}
      <Grid container spacing={3}>
        {/* Recent Jobs */}
        <Grid item xs={12} md={8}>
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
          >
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
                  <Typography variant="h6">Recent Job Matches</Typography>
                  <Button
                    variant="outlined"
                    size="small"
                    onClick={() => navigate('/jobs')}
                  >
                    View All
                  </Button>
                </Box>
                
                {mockRecentJobs.map((job, index) => (
                  <Box
                    key={job.id}
                    sx={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'center',
                      p: 2,
                      mb: 2,
                      border: '1px solid',
                      borderColor: 'divider',
                      borderRadius: 2,
                      '&:hover': {
                        bgcolor: 'action.hover',
                      },
                    }}
                  >
                    <Box>
                      <Typography variant="subtitle1" sx={{ fontWeight: 'bold' }}>
                        {job.title}
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        {job.company} • {job.location}
                      </Typography>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 1 }}>
                        <Chip
                          label={`${job.matchScore}% match`}
                          size="small"
                          color={job.matchScore >= 80 ? 'success' : job.matchScore >= 60 ? 'warning' : 'default'}
                        />
                        {job.remote && (
                          <Chip label="Remote" size="small" variant="outlined" />
                        )}
                      </Box>
                    </Box>
                    <Button
                      variant="contained"
                      size="small"
                      onClick={() => navigate(`/jobs/${job.id}`)}
                    >
                      Apply
                    </Button>
                  </Box>
                ))}
              </CardContent>
            </Card>
          </motion.div>
        </Grid>

        {/* Quick Actions & Status */}
        <Grid item xs={12} md={4}>
          <Grid container spacing={3}>
            {/* Quick Actions */}
            <Grid item xs={12}>
              <motion.div
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.5, delay: 0.3 }}
              >
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Quick Actions
                    </Typography>
                    <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
                      <QuickActionCard
                        title="Start Scraping"
                        description="Manually trigger job scraping"
                        action="Start Now"
                        onClick={() => navigate('/scraping')}
                        color="#1976d2"
                      />
                      <QuickActionCard
                        title="View Applications"
                        description="Check your application status"
                        action="View All"
                        onClick={() => navigate('/applications')}
                        color="#dc004e"
                      />
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            </Grid>

            {/* Application Status */}
            <Grid item xs={12}>
              <motion.div
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.5, delay: 0.4 }}
              >
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Application Status
                    </Typography>
                    
                    <Box sx={{ mb: 2 }}>
                      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                        <Typography variant="body2">Submitted</Typography>
                        <Typography variant="body2">{mockStats.submittedApplications}</Typography>
                      </Box>
                      <LinearProgress
                        variant="determinate"
                        value={(mockStats.submittedApplications / mockStats.totalApplications) * 100}
                        sx={{ height: 8, borderRadius: 4 }}
                      />
                    </Box>

                    <Box sx={{ mb: 2 }}>
                      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                        <Typography variant="body2">Pending</Typography>
                        <Typography variant="body2">{mockStats.pendingApplications}</Typography>
                      </Box>
                      <LinearProgress
                        variant="determinate"
                        value={(mockStats.pendingApplications / mockStats.totalApplications) * 100}
                        sx={{ height: 8, borderRadius: 4, bgcolor: 'warning.light' }}
                      />
                    </Box>

                    <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 3 }}>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                        <CheckCircleIcon color="success" fontSize="small" />
                        <Typography variant="body2">{mockStats.acceptedApplications}</Typography>
                      </Box>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                        <ErrorIcon color="error" fontSize="small" />
                        <Typography variant="body2">{mockStats.rejectedApplications}</Typography>
                      </Box>
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            </Grid>
          </Grid>
        </Grid>
      </Grid>

      {/* Charts Section */}
      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12}>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.5 }}
          >
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Applications This Week
                </Typography>
                <Box sx={{ height: 300 }}>
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={mockChartData}>
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis dataKey="name" />
                      <YAxis />
                      <Tooltip />
                      <Bar dataKey="applications" fill="#1976d2" />
                    </BarChart>
                  </ResponsiveContainer>
                </Box>
              </CardContent>
            </Card>
          </motion.div>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;
