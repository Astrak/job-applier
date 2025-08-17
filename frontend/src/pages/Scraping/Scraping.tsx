import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Button,
  Chip,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Alert,
  LinearProgress,
  Switch,
  FormControlLabel,
  Accordion,
  AccordionSummary,
  AccordionDetails,
} from '@mui/material';
import {
  Scraping as ScrapingIcon,
  PlayArrow as PlayIcon,
  Stop as StopIcon,
  Schedule as ScheduleIcon,
  History as HistoryIcon,
  Settings as SettingsIcon,
  ExpandMore as ExpandMoreIcon,
  CheckCircle as CheckCircleIcon,
  Error as ErrorIcon,
  Pending as PendingIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';

// Mock data - replace with actual API calls
const mockScrapingStatus = {
  status: 'running',
  message: 'Scraping is currently running',
  next_run: '2 hours',
  last_run: '2024-01-15T08:00:00Z',
  total_jobs_scraped: 1247,
  jobs_today: 23,
};

const mockScrapingLogs = [
  {
    id: 1,
    job_board: 'LinkedIn',
    started_at: '2024-01-15T08:00:00Z',
    completed_at: '2024-01-15T08:45:00Z',
    status: 'completed',
    jobs_found: 45,
    jobs_added: 23,
    errors: null,
  },
  {
    id: 2,
    job_board: 'Indeed',
    started_at: '2024-01-15T08:00:00Z',
    completed_at: '2024-01-15T08:30:00Z',
    status: 'completed',
    jobs_found: 38,
    jobs_added: 19,
    errors: null,
  },
  {
    id: 3,
    job_board: 'Glassdoor',
    started_at: '2024-01-15T08:00:00Z',
    completed_at: null,
    status: 'running',
    jobs_found: 0,
    jobs_added: 0,
    errors: null,
  },
];

const mockCaptchaLogs = [
  {
    id: 1,
    job_board: 'LinkedIn',
    captcha_type: 'reCAPTCHA',
    solved_at: '2024-01-15T08:15:00Z',
    solving_time_seconds: 12.5,
    success: true,
    error_message: null,
  },
  {
    id: 2,
    job_board: 'Indeed',
    captcha_type: 'hCaptcha',
    solved_at: '2024-01-15T08:20:00Z',
    solving_time_seconds: 8.2,
    success: true,
    error_message: null,
  },
];

const Scraping: React.FC = () => {
  const [startScrapingDialog, setStartScrapingDialog] = useState(false);
  const [selectedJobBoards, setSelectedJobBoards] = useState<string[]>(['LinkedIn', 'Indeed']);
  const [forceScrape, setForceScrape] = useState(false);
  const [scheduleInterval, setScheduleInterval] = useState(24);

  const queryClient = useQueryClient();

  // Mock queries - replace with actual API calls
  const { data: scrapingStatus, isLoading: statusLoading } = useQuery(['scraping-status'], () => {
    return new Promise((resolve) => {
      setTimeout(() => resolve(mockScrapingStatus), 1000);
    });
  });

  const { data: scrapingLogs, isLoading: logsLoading } = useQuery(['scraping-logs'], () => {
    return new Promise((resolve) => {
      setTimeout(() => resolve(mockScrapingLogs), 1000);
    });
  });

  const { data: captchaLogs, isLoading: captchaLoading } = useQuery(['captcha-logs'], () => {
    return new Promise((resolve) => {
      setTimeout(() => resolve(mockCaptchaLogs), 1000);
    });
  });

  const startScrapingMutation = useMutation(
    async (scrapingData: any) => {
      // Mock API call - replace with actual
      console.log('Starting scraping:', scrapingData);
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 2000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Scraping job started successfully!');
        setStartScrapingDialog(false);
        queryClient.invalidateQueries(['scraping-status']);
        queryClient.invalidateQueries(['scraping-logs']);
      },
      onError: (error) => {
        toast.error('Failed to start scraping job');
      },
    }
  );

  const stopScrapingMutation = useMutation(
    async () => {
      // Mock API call - replace with actual
      console.log('Stopping scraping');
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 1000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Scraping stopped successfully!');
        queryClient.invalidateQueries(['scraping-status']);
      },
      onError: (error) => {
        toast.error('Failed to stop scraping');
      },
    }
  );

  const updateScheduleMutation = useMutation(
    async (interval: number) => {
      // Mock API call - replace with actual
      console.log('Updating schedule interval:', interval);
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 1000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Schedule updated successfully!');
        queryClient.invalidateQueries(['scraping-status']);
      },
      onError: (error) => {
        toast.error('Failed to update schedule');
      },
    }
  );

  const handleStartScraping = () => {
    const scrapingData = {
      job_boards: selectedJobBoards,
      force: forceScrape,
    };

    startScrapingMutation.mutate(scrapingData);
  };

  const handleStopScraping = () => {
    if (window.confirm('Are you sure you want to stop all scraping jobs?')) {
      stopScrapingMutation.mutate();
    }
  };

  const handleUpdateSchedule = () => {
    updateScheduleMutation.mutate(scheduleInterval);
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed':
        return 'success';
      case 'running':
        return 'info';
      case 'failed':
        return 'error';
      default:
        return 'default';
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircleIcon />;
      case 'running':
        return <PendingIcon />;
      case 'failed':
        return <ErrorIcon />;
      default:
        return <PendingIcon />;
    }
  };

  return (
    <Box>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
          Job Scraping Management
        </Typography>
      </motion.div>

      {/* Current Status */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.1 }}
      >
        <Card sx={{ mb: 4 }}>
          <CardContent>
            <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
              <Typography variant="h6">Current Status</Typography>
              <Box sx={{ display: 'flex', gap: 2 }}>
                <Button
                  variant="contained"
                  startIcon={<PlayIcon />}
                  onClick={() => setStartScrapingDialog(true)}
                  disabled={scrapingStatus?.status === 'running'}
                >
                  Start Scraping
                </Button>
                <Button
                  variant="outlined"
                  startIcon={<StopIcon />}
                  onClick={handleStopScraping}
                  disabled={scrapingStatus?.status !== 'running'}
                  color="error"
                >
                  Stop Scraping
                </Button>
              </Box>
            </Box>

            {statusLoading ? (
              <LinearProgress />
            ) : (
              <Grid container spacing={3}>
                <Grid item xs={12} md={3}>
                  <Box sx={{ textAlign: 'center' }}>
                    <Chip
                      icon={<ScrapingIcon />}
                      label={scrapingStatus?.status?.charAt(0).toUpperCase() + scrapingStatus?.status?.slice(1)}
                      color={scrapingStatus?.status === 'running' ? 'success' : 'default'}
                      size="large"
                    />
                    <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                      Status
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} md={3}>
                  <Box sx={{ textAlign: 'center' }}>
                    <Typography variant="h4" color="primary">
                      {scrapingStatus?.total_jobs_scraped?.toLocaleString()}
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      Total Jobs Scraped
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} md={3}>
                  <Box sx={{ textAlign: 'center' }}>
                    <Typography variant="h4" color="success.main">
                      {scrapingStatus?.jobs_today}
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      Jobs Today
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} md={3}>
                  <Box sx={{ textAlign: 'center' }}>
                    <Typography variant="h6" color="text.secondary">
                      Next Run: {scrapingStatus?.next_run}
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      Last Run: {new Date(scrapingStatus?.last_run).toLocaleString()}
                    </Typography>
                  </Box>
                </Grid>
              </Grid>
            )}
          </CardContent>
        </Card>
      </motion.div>

      {/* Schedule Settings */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.2 }}
      >
        <Card sx={{ mb: 4 }}>
          <CardContent>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <ScheduleIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Schedule Settings</Typography>
            </Box>
            
            <Grid container spacing={3} alignItems="center">
              <Grid item xs={12} md={4}>
                <FormControl fullWidth>
                  <InputLabel>Scraping Interval</InputLabel>
                  <Select
                    value={scheduleInterval}
                    label="Scraping Interval"
                    onChange={(e) => setScheduleInterval(e.target.value as number)}
                  >
                    <MenuItem value={1}>Every hour</MenuItem>
                    <MenuItem value={6}>Every 6 hours</MenuItem>
                    <MenuItem value={12}>Every 12 hours</MenuItem>
                    <MenuItem value={24}>Every 24 hours</MenuItem>
                    <MenuItem value={48}>Every 48 hours</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} md={4}>
                <Typography variant="body2" color="text.secondary">
                  Current schedule: Every {scheduleInterval} hour(s)
                </Typography>
              </Grid>
              <Grid item xs={12} md={4}>
                <Button
                  variant="outlined"
                  onClick={handleUpdateSchedule}
                  disabled={updateScheduleMutation.isLoading}
                >
                  {updateScheduleMutation.isLoading ? 'Updating...' : 'Update Schedule'}
                </Button>
              </Grid>
            </Grid>
          </CardContent>
        </Card>
      </motion.div>

      {/* Scraping Logs */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.3 }}
      >
        <Accordion defaultExpanded>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <HistoryIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Recent Scraping Logs</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            {logsLoading ? (
              <LinearProgress />
            ) : (
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Job Board</TableCell>
                      <TableCell>Started</TableCell>
                      <TableCell>Completed</TableCell>
                      <TableCell>Status</TableCell>
                      <TableCell>Jobs Found</TableCell>
                      <TableCell>Jobs Added</TableCell>
                      <TableCell>Errors</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {scrapingLogs?.map((log: any) => (
                      <TableRow key={log.id}>
                        <TableCell>
                          <Chip label={log.job_board} size="small" />
                        </TableCell>
                        <TableCell>
                          {new Date(log.started_at).toLocaleString()}
                        </TableCell>
                        <TableCell>
                          {log.completed_at ? new Date(log.completed_at).toLocaleString() : 'Running...'}
                        </TableCell>
                        <TableCell>
                          <Chip
                            icon={getStatusIcon(log.status)}
                            label={log.status.charAt(0).toUpperCase() + log.status.slice(1)}
                            color={getStatusColor(log.status) as any}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>{log.jobs_found}</TableCell>
                        <TableCell>{log.jobs_added}</TableCell>
                        <TableCell>
                          {log.errors ? (
                            <Chip label="Errors" color="error" size="small" />
                          ) : (
                            <Chip label="None" color="success" size="small" />
                          )}
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            )}
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Captcha Logs */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.4 }}
      >
        <Accordion>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <SettingsIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Captcha Solving Logs</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            {captchaLoading ? (
              <LinearProgress />
            ) : (
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Job Board</TableCell>
                      <TableCell>Captcha Type</TableCell>
                      <TableCell>Solved At</TableCell>
                      <TableCell>Solving Time</TableCell>
                      <TableCell>Success</TableCell>
                      <TableCell>Error</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {captchaLogs?.map((log: any) => (
                      <TableRow key={log.id}>
                        <TableCell>
                          <Chip label={log.job_board} size="small" />
                        </TableCell>
                        <TableCell>{log.captcha_type}</TableCell>
                        <TableCell>
                          {new Date(log.solved_at).toLocaleString()}
                        </TableCell>
                        <TableCell>{log.solving_time_seconds}s</TableCell>
                        <TableCell>
                          <Chip
                            icon={log.success ? <CheckCircleIcon /> : <ErrorIcon />}
                            label={log.success ? 'Success' : 'Failed'}
                            color={log.success ? 'success' : 'error'}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>
                          {log.error_message || 'None'}
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            )}
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Start Scraping Dialog */}
      <Dialog
        open={startScrapingDialog}
        onClose={() => setStartScrapingDialog(false)}
        maxWidth="sm"
        fullWidth
      >
        <DialogTitle>Start New Scraping Job</DialogTitle>
        <DialogContent>
          <Box sx={{ mb: 3 }}>
            <Alert severity="info">
              This will start a new scraping job for the selected job boards.
            </Alert>
          </Box>

          <Typography variant="subtitle2" gutterBottom>
            Select Job Boards
          </Typography>
          <FormControl fullWidth sx={{ mb: 2 }}>
            <InputLabel>Job Boards</InputLabel>
            <Select
              multiple
              value={selectedJobBoards}
              label="Job Boards"
              onChange={(e) => setSelectedJobBoards(e.target.value as string[])}
            >
              <MenuItem value="LinkedIn">LinkedIn</MenuItem>
              <MenuItem value="Indeed">Indeed</MenuItem>
              <MenuItem value="Glassdoor">Glassdoor</MenuItem>
              <MenuItem value="Stack Overflow">Stack Overflow</MenuItem>
            </Select>
          </FormControl>

          <FormControlLabel
            control={
              <Switch
                checked={forceScrape}
                onChange={(e) => setForceScrape(e.target.checked)}
              />
            }
            label="Force scraping (ignore if already running)"
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setStartScrapingDialog(false)}>
            Cancel
          </Button>
          <Button
            variant="contained"
            onClick={handleStartScraping}
            disabled={startScrapingMutation.isLoading}
          >
            {startScrapingMutation.isLoading ? 'Starting...' : 'Start Scraping'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Scraping;
