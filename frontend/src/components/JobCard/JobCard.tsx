import React from 'react';
import {
  Card,
  CardContent,
  Typography,
  Box,
  Chip,
  Button,
  IconButton,
  Tooltip,
  Divider
} from '@mui/material';
import {
  Work as WorkIcon,
  Business as BusinessIcon,
  LocationOn as LocationIcon,
  Computer as ComputerIcon,
  AttachMoney as MoneyIcon,
  Schedule as ScheduleIcon,
  Star as StarIcon,
  BookmarkBorder as BookmarkIcon,
  Share as ShareIcon
} from '@mui/icons-material';
import { motion } from 'framer-motion';

interface JobCardProps {
  job: {
    id: string;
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
    posted_date: string;
    match_score: number;
    job_board: string;
  };
  onApply: (jobId: string) => void;
  onSave: (jobId: string) => void;
  onShare: (jobId: string) => void;
}

const JobCard: React.FC<JobCardProps> = ({
  job,
  onApply,
  onSave,
  onShare
}) => {
  const formatSalary = () => {
    if (!job.salary_min && !job.salary_max) return 'Salary not specified';
    
    const min = job.salary_min ? `${job.salary_currency || '$'}${job.salary_min.toLocaleString()}` : '';
    const max = job.salary_max ? `${job.salary_currency || '$'}${job.salary_max.toLocaleString()}` : '';
    
    if (min && max) return `${min} - ${max}`;
    return min || max;
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffTime = Math.abs(now.getTime() - date.getTime());
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    
    if (diffDays === 0) return 'Today';
    if (diffDays === 1) return 'Yesterday';
    if (diffDays < 7) return `${diffDays} days ago`;
    if (diffDays < 30) return `${Math.ceil(diffDays / 7)} weeks ago`;
    return date.toLocaleDateString();
  };

  const getMatchScoreColor = (score: number) => {
    if (score >= 80) return 'success';
    if (score >= 60) return 'warning';
    return 'error';
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      whileHover={{ y: -4 }}
    >
      <Card
        sx={{
          height: '100%',
          display: 'flex',
          flexDirection: 'column',
          '&:hover': {
            boxShadow: '0 8px 25px rgba(0,0,0,0.15)',
            transition: 'all 0.3s ease'
          }
        }}
      >
        <CardContent sx={{ flexGrow: 1, p: 3 }}>
          {/* Header */}
          <Box display="flex" justifyContent="space-between" alignItems="flex-start" mb={2}>
            <Box flex={1}>
              <Typography variant="h6" component="h3" gutterBottom sx={{ fontWeight: 'bold', lineHeight: 1.2 }}>
                {job.title}
              </Typography>
              <Box display="flex" alignItems="center" gap={1} mb={1}>
                <BusinessIcon color="action" fontSize="small" />
                <Typography variant="body2" color="text.secondary">
                  {job.company}
                </Typography>
              </Box>
            </Box>
            
            <Box display="flex" gap={1}>
              <Tooltip title="Save job">
                <IconButton size="small" onClick={() => onSave(job.id)}>
                  <BookmarkIcon />
                </IconButton>
              </Tooltip>
              <Tooltip title="Share job">
                <IconButton size="small" onClick={() => onShare(job.id)}>
                  <ShareIcon />
                </IconButton>
              </Tooltip>
            </Box>
          </Box>

          {/* Match Score */}
          <Box display="flex" alignItems="center" gap={1} mb={2}>
            <StarIcon color="primary" fontSize="small" />
            <Typography variant="body2" component="span">
              Match Score:
            </Typography>
            <Chip
              label={`${job.match_score}%`}
              color={getMatchScoreColor(job.match_score) as any}
              size="small"
              sx={{ fontWeight: 'bold' }}
            />
          </Box>

          {/* Location and Remote */}
          <Box display="flex" alignItems="center" gap={2} mb={2}>
            <Box display="flex" alignItems="center" gap={0.5}>
              <LocationIcon color="action" fontSize="small" />
              <Typography variant="body2" color="text.secondary">
                {job.location}
              </Typography>
            </Box>
            {job.remote && (
              <Chip
                icon={<ComputerIcon />}
                label="Remote"
                color="success"
                size="small"
                variant="outlined"
              />
            )}
          </Box>

          {/* Salary */}
          <Box display="flex" alignItems="center" gap={0.5} mb={2}>
            <MoneyIcon color="action" fontSize="small" />
            <Typography variant="body2" color="text.secondary">
              {formatSalary()}
            </Typography>
          </Box>

          {/* Posted Date */}
          <Box display="flex" alignItems="center" gap={0.5} mb={2}>
            <ScheduleIcon color="action" fontSize="small" />
            <Typography variant="body2" color="text.secondary">
              Posted {formatDate(job.posted_date)}
            </Typography>
          </Box>

          {/* Job Board */}
          <Box mb={2}>
            <Chip
              label={job.job_board}
              size="small"
              variant="outlined"
              color="info"
            />
          </Box>

          <Divider sx={{ my: 2 }} />

          {/* Description Preview */}
          <Typography variant="body2" color="text.secondary" sx={{ mb: 2, lineHeight: 1.5 }}>
            {job.description.length > 150
              ? `${job.description.substring(0, 150)}...`
              : job.description
            }
          </Typography>

          {/* Requirements Preview */}
          {job.requirements.length > 0 && (
            <Box mb={2}>
              <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                <strong>Requirements:</strong>
              </Typography>
              <Box display="flex" flexWrap="wrap" gap={0.5}>
                {job.requirements.slice(0, 3).map((req, index) => (
                  <Chip
                    key={index}
                    label={req}
                    size="small"
                    variant="outlined"
                    sx={{ fontSize: '0.75rem' }}
                  />
                ))}
                {job.requirements.length > 3 && (
                  <Chip
                    label={`+${job.requirements.length - 3} more`}
                    size="small"
                    variant="outlined"
                    sx={{ fontSize: '0.75rem' }}
                  />
                )}
              </Box>
            </Box>
          )}

          {/* Action Buttons */}
          <Box display="flex" gap={1} mt="auto">
            <Button
              variant="contained"
              fullWidth
              onClick={() => onApply(job.id)}
              sx={{ fontWeight: 'bold' }}
            >
              Apply Now
            </Button>
          </Box>
        </CardContent>
      </Card>
    </motion.div>
  );
};

export default JobCard;
