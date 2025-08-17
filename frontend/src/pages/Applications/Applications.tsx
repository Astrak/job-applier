import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Chip,
  Button,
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
} from '@mui/material';
import {
  Assignment as AssignmentIcon,
  CheckCircle as CheckCircleIcon,
  Pending as PendingIcon,
  Error as ErrorIcon,
  Visibility as ViewIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';

// Mock data - replace with actual API calls
const mockApplications = [
  {
    id: 1,
    job_title: 'Senior Software Engineer',
    company: 'Tech Corp',
    status: 'submitted',
    applied_at: '2024-01-15T10:30:00Z',
    cover_letter: 'Dear Hiring Manager...',
    match_score: 92,
  },
  {
    id: 2,
    job_title: 'Full Stack Developer',
    company: 'Startup Inc',
    status: 'pending',
    applied_at: '2024-01-14T14:20:00Z',
    cover_letter: 'I am writing to express...',
    match_score: 87,
  },
  {
    id: 3,
    job_title: 'DevOps Engineer',
    company: 'Enterprise Ltd',
    status: 'accepted',
    applied_at: '2024-01-13T09:15:00Z',
    cover_letter: 'Thank you for considering...',
    match_score: 76,
  },
];

const statusColors = {
  pending: 'warning',
  submitted: 'info',
  accepted: 'success',
  rejected: 'error',
};

const statusIcons = {
  pending: <PendingIcon />,
  submitted: <AssignmentIcon />,
  accepted: <CheckCircleIcon />,
  rejected: <ErrorIcon />,
};

const Applications: React.FC = () => {
  const [statusFilter, setStatusFilter] = useState('all');
  const [selectedApplication, setSelectedApplication] = useState<any>(null);
  const [viewDialogOpen, setViewDialogOpen] = useState(false);
  const [editDialogOpen, setEditDialogOpen] = useState(false);
  const [coverLetter, setCoverLetter] = useState('');

  const queryClient = useQueryClient();

  // Mock query - replace with actual API call
  const { data: applications, isLoading } = useQuery(['applications', statusFilter], () => {
    return new Promise((resolve) => {
      setTimeout(() => {
        if (statusFilter === 'all') {
          resolve(mockApplications);
        } else {
          resolve(mockApplications.filter((app: any) => app.status === statusFilter));
        }
      }, 1000);
    });
  });

  const updateApplicationMutation = useMutation(
    async (applicationData: any) => {
      // Mock API call - replace with actual
      console.log('Updating application:', applicationData);
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 1000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Application updated successfully!');
        setEditDialogOpen(false);
        setSelectedApplication(null);
        setCoverLetter('');
        queryClient.invalidateQueries(['applications']);
      },
      onError: (error) => {
        toast.error('Failed to update application');
      },
    }
  );

  const deleteApplicationMutation = useMutation(
    async (applicationId: number) => {
      // Mock API call - replace with actual
      console.log('Deleting application:', applicationId);
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 1000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Application deleted successfully!');
        queryClient.invalidateQueries(['applications']);
      },
      onError: (error) => {
        toast.error('Failed to delete application');
      },
    }
  );

  const handleView = (application: any) => {
    setSelectedApplication(application);
    setViewDialogOpen(true);
  };

  const handleEdit = (application: any) => {
    setSelectedApplication(application);
    setCoverLetter(application.cover_letter);
    setEditDialogOpen(true);
  };

  const handleDelete = (applicationId: number) => {
    if (window.confirm('Are you sure you want to delete this application?')) {
      deleteApplicationMutation.mutate(applicationId);
    }
  };

  const handleUpdateApplication = () => {
    if (!selectedApplication) return;

    const applicationData = {
      id: selectedApplication.id,
      cover_letter: coverLetter,
    };

    updateApplicationMutation.mutate(applicationData);
  };

  const filteredApplications = applications || [];

  return (
    <Box>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
          My Applications
        </Typography>
      </motion.div>

      {/* Filters and Stats */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.1 }}
      >
        <Grid container spacing={3} sx={{ mb: 4 }}>
          <Grid item xs={12} md={3}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Total Applications
                </Typography>
                <Typography variant="h4" color="primary">
                  {mockApplications.length}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={3}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Pending
                </Typography>
                <Typography variant="h4" color="warning.main">
                  {mockApplications.filter((app: any) => app.status === 'pending').length}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={3}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Submitted
                </Typography>
                <Typography variant="h4" color="info.main">
                  {mockApplications.filter((app: any) => app.status === 'submitted').length}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={3}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Accepted
                </Typography>
                <Typography variant="h4" color="success.main">
                  {mockApplications.filter((app: any) => app.status === 'accepted').length}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </motion.div>

      {/* Filters */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.2 }}
      >
        <Card sx={{ mb: 4 }}>
          <CardContent>
            <Box sx={{ display: 'flex', gap: 2, alignItems: 'center' }}>
              <Typography variant="h6">Filter by Status:</Typography>
              <FormControl sx={{ minWidth: 200 }}>
                <InputLabel>Status</InputLabel>
                <Select
                  value={statusFilter}
                  label="Status"
                  onChange={(e) => setStatusFilter(e.target.value)}
                >
                  <MenuItem value="all">All Applications</MenuItem>
                  <MenuItem value="pending">Pending</MenuItem>
                  <MenuItem value="submitted">Submitted</MenuItem>
                  <MenuItem value="accepted">Accepted</MenuItem>
                  <MenuItem value="rejected">Rejected</MenuItem>
                </Select>
              </FormControl>
            </Box>
          </CardContent>
        </Card>
      </motion.div>

      {/* Applications Table */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.3 }}
      >
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom sx={{ mb: 3 }}>
              Application History
            </Typography>

            {isLoading ? (
              <Box sx={{ width: '100%' }}>
                <LinearProgress />
              </Box>
            ) : (
              <TableContainer component={Paper} variant="outlined">
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Job Title</TableCell>
                      <TableCell>Company</TableCell>
                      <TableCell>Status</TableCell>
                      <TableCell>Applied Date</TableCell>
                      <TableCell>Match Score</TableCell>
                      <TableCell>Actions</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {filteredApplications.map((application: any) => (
                      <TableRow key={application.id}>
                        <TableCell>
                          <Typography variant="subtitle2" sx={{ fontWeight: 'bold' }}>
                            {application.job_title}
                          </Typography>
                        </TableCell>
                        <TableCell>{application.company}</TableCell>
                        <TableCell>
                          <Chip
                            icon={statusIcons[application.status as keyof typeof statusIcons]}
                            label={application.status.charAt(0).toUpperCase() + application.status.slice(1)}
                            color={statusColors[application.status as keyof typeof statusColors] as any}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>
                          {new Date(application.applied_at).toLocaleDateString()}
                        </TableCell>
                        <TableCell>
                          <Chip
                            label={`${application.match_score}%`}
                            color={application.match_score >= 80 ? 'success' : application.match_score >= 60 ? 'warning' : 'default'}
                            size="small"
                          />
                        </TableCell>
                        <TableCell>
                          <Box sx={{ display: 'flex', gap: 1 }}>
                            <Button
                              size="small"
                              startIcon={<ViewIcon />}
                              onClick={() => handleView(application)}
                            >
                              View
                            </Button>
                            <Button
                              size="small"
                              startIcon={<EditIcon />}
                              onClick={() => handleEdit(application)}
                            >
                              Edit
                            </Button>
                            <Button
                              size="small"
                              startIcon={<DeleteIcon />}
                              color="error"
                              onClick={() => handleDelete(application.id)}
                            >
                              Delete
                            </Button>
                          </Box>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            )}

            {filteredApplications.length === 0 && !isLoading && (
              <Box sx={{ textAlign: 'center', py: 8 }}>
                <Typography variant="h6" color="text.secondary" gutterBottom>
                  No applications found
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {statusFilter === 'all' ? 'Start applying to jobs to see your applications here.' : 'No applications with this status.'}
                </Typography>
              </Box>
            )}
          </CardContent>
        </Card>
      </motion.div>

      {/* View Application Dialog */}
      <Dialog
        open={viewDialogOpen}
        onClose={() => setViewDialogOpen(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          Application Details - {selectedApplication?.job_title}
        </DialogTitle>
        <DialogContent>
          {selectedApplication && (
            <Box>
              <Grid container spacing={2} sx={{ mb: 3 }}>
                <Grid item xs={6}>
                  <Typography variant="subtitle2" color="text.secondary">
                    Company
                  </Typography>
                  <Typography variant="body1">
                    {selectedApplication.company}
                  </Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="subtitle2" color="text.secondary">
                    Status
                  </Typography>
                  <Chip
                    icon={statusIcons[selectedApplication.status as keyof typeof statusIcons]}
                    label={selectedApplication.status.charAt(0).toUpperCase() + selectedApplication.status.slice(1)}
                    color={statusColors[selectedApplication.status as keyof typeof statusColors] as any}
                  />
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="subtitle2" color="text.secondary">
                    Applied Date
                  </Typography>
                  <Typography variant="body1">
                    {new Date(selectedApplication.applied_at).toLocaleString()}
                  </Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="subtitle2" color="text.secondary">
                    Match Score
                  </Typography>
                  <Chip
                    label={`${selectedApplication.match_score}%`}
                    color={selectedApplication.match_score >= 80 ? 'success' : selectedApplication.match_score >= 60 ? 'warning' : 'default'}
                  />
                </Grid>
              </Grid>

              <Typography variant="subtitle2" color="text.secondary" gutterBottom>
                Cover Letter
              </Typography>
              <Paper variant="outlined" sx={{ p: 2, bgcolor: 'grey.50' }}>
                <Typography variant="body2" sx={{ whiteSpace: 'pre-wrap' }}>
                  {selectedApplication.cover_letter}
                </Typography>
              </Paper>
            </Box>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setViewDialogOpen(false)}>
            Close
          </Button>
          <Button
            variant="contained"
            onClick={() => {
              setViewDialogOpen(false);
              handleEdit(selectedApplication);
            }}
          >
            Edit Application
          </Button>
        </DialogActions>
      </Dialog>

      {/* Edit Application Dialog */}
      <Dialog
        open={editDialogOpen}
        onClose={() => setEditDialogOpen(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          Edit Application - {selectedApplication?.job_title}
        </DialogTitle>
        <DialogContent>
          <Box sx={{ mb: 3 }}>
            <Alert severity="info">
              You can edit your cover letter and other application details here.
            </Alert>
          </Box>

          <Typography variant="subtitle2" gutterBottom>
            Cover Letter
          </Typography>
          <TextField
            fullWidth
            multiline
            rows={8}
            value={coverLetter}
            onChange={(e) => setCoverLetter(e.target.value)}
            placeholder="Your cover letter..."
            variant="outlined"
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setEditDialogOpen(false)}>
            Cancel
          </Button>
          <Button
            variant="contained"
            onClick={handleUpdateApplication}
            disabled={updateApplicationMutation.isLoading}
          >
            {updateApplicationMutation.isLoading ? 'Updating...' : 'Update Application'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Applications;
