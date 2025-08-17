import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  TextField,
  Button,
  Switch,
  FormControlLabel,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Chip,
  Divider,
  Alert,
  LinearProgress,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  List,
  ListItem,
  ListItemText,
  ListItemSecondaryAction,
} from '@mui/material';
import {
  Settings as SettingsIcon,
  Person as PersonIcon,
  Work as WorkIcon,
  LocationOn as LocationIcon,
  Security as SecurityIcon,
  Notifications as NotificationsIcon,
  ExpandMore as ExpandMoreIcon,
  Save as SaveIcon,
  Cancel as CancelIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from 'react-query';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';

// Mock data - replace with actual API calls
const mockUserSettings = {
  personal: {
    name: 'John Doe',
    email: 'john.doe@example.com',
    phone: '+1 (555) 123-4567',
    location: 'San Francisco, CA',
    linkedin: 'linkedin.com/in/johndoe',
    portfolio: 'johndoe.dev',
  },
  preferences: {
    remote_preference: true,
    relocation_willingness: false,
    salary_min: 80000,
    salary_max: 150000,
    preferred_locations: ['San Francisco, CA', 'New York, NY', 'Remote'],
    job_types: ['Full-time', 'Contract'],
    experience_level: 'Mid-level',
  },
  skills: [
    { name: 'Python', level: 'Advanced', years: 5 },
    { name: 'JavaScript', level: 'Advanced', years: 4 },
    { name: 'React', level: 'Intermediate', years: 3 },
    { name: 'Node.js', level: 'Intermediate', years: 3 },
    { name: 'AWS', level: 'Beginner', years: 1 },
  ],
  notifications: {
    email_notifications: true,
    job_alerts: true,
    application_updates: true,
    scraping_reports: false,
  },
  scraping: {
    enabled_job_boards: ['LinkedIn', 'Indeed', 'Glassdoor'],
    scraping_frequency: 24,
    max_jobs_per_scrape: 100,
    auto_apply: false,
    cover_letter_generation: true,
  },
};

const Settings: React.FC = () => {
  const [settings, setSettings] = useState(mockUserSettings);
  const [editing, setEditing] = useState(false);
  const [newSkill, setNewSkill] = useState({ name: '', level: 'Beginner', years: 1 });

  const queryClient = useQueryClient();

  // Mock query - replace with actual API call
  const { data: userSettings, isLoading } = useQuery(['user-settings'], () => {
    return new Promise((resolve) => {
      setTimeout(() => resolve(mockUserSettings), 1000);
    });
  });

  const updateSettingsMutation = useMutation(
    async (newSettings: any) => {
      // Mock API call - replace with actual
      console.log('Updating settings:', newSettings);
      return new Promise((resolve) => {
        setTimeout(() => resolve({ success: true }), 2000);
      });
    },
    {
      onSuccess: () => {
        toast.success('Settings updated successfully!');
        setEditing(false);
        queryClient.invalidateQueries(['user-settings']);
      },
      onError: (error) => {
        toast.error('Failed to update settings');
      },
    }
  );

  const handleSave = () => {
    updateSettingsMutation.mutate(settings);
  };

  const handleCancel = () => {
    setSettings(mockUserSettings);
    setEditing(false);
  };

  const handleAddSkill = () => {
    if (newSkill.name.trim()) {
      setSettings({
        ...settings,
        skills: [...settings.skills, { ...newSkill, id: Date.now() }],
      });
      setNewSkill({ name: '', level: 'Beginner', years: 1 });
    }
  };

  const handleRemoveSkill = (skillName: string) => {
    setSettings({
      ...settings,
      skills: settings.skills.filter(skill => skill.name !== skillName),
    });
  };

  const handleInputChange = (section: string, field: string, value: any) => {
    setSettings({
      ...settings,
      [section]: {
        ...settings[section as keyof typeof settings],
        [field]: value,
      },
    });
  };

  const handleArrayChange = (section: string, field: string, value: any[]) => {
    setSettings({
      ...settings,
      [section]: {
        ...settings[section as keyof typeof settings],
        [field]: value,
      },
    });
  };

  if (isLoading) {
    return (
      <Box sx={{ width: '100%' }}>
        <LinearProgress />
      </Box>
    );
  }

  return (
    <Box>
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
          <Typography variant="h4">
            Settings
          </Typography>
          <Box sx={{ display: 'flex', gap: 2 }}>
            {editing ? (
              <>
                <Button
                  variant="outlined"
                  startIcon={<CancelIcon />}
                  onClick={handleCancel}
                >
                  Cancel
                </Button>
                <Button
                  variant="contained"
                  startIcon={<SaveIcon />}
                  onClick={handleSave}
                  disabled={updateSettingsMutation.isLoading}
                >
                  {updateSettingsMutation.isLoading ? 'Saving...' : 'Save Changes'}
                </Button>
              </>
            ) : (
              <Button
                variant="contained"
                startIcon={<SettingsIcon />}
                onClick={() => setEditing(true)}
              >
                Edit Settings
              </Button>
            )}
          </Box>
        </Box>
      </motion.div>

      {/* Personal Information */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.1 }}
      >
        <Accordion defaultExpanded>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <PersonIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Personal Information</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            <Grid container spacing={3}>
              <Grid item xs={12} md={6}>
                <TextField
                  fullWidth
                  label="Full Name"
                  value={settings.personal.name}
                  onChange={(e) => handleInputChange('personal', 'name', e.target.value)}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                />
                <TextField
                  fullWidth
                  label="Email"
                  value={settings.personal.email}
                  onChange={(e) => handleInputChange('personal', 'email', e.target.value)}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                />
                <TextField
                  fullWidth
                  label="Phone"
                  value={settings.personal.phone}
                  onChange={(e) => handleInputChange('personal', 'phone', e.target.value)}
                  disabled={!editing}
                />
              </Grid>
              <Grid item xs={12} md={6}>
                <TextField
                  fullWidth
                  label="Location"
                  value={settings.personal.location}
                  onChange={(e) => handleInputChange('personal', 'location', e.target.value)}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                />
                <TextField
                  fullWidth
                  label="LinkedIn Profile"
                  value={settings.personal.linkedin}
                  onChange={(e) => handleInputChange('personal', 'linkedin', e.target.value)}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                />
                <TextField
                  fullWidth
                  label="Portfolio Website"
                  value={settings.personal.portfolio}
                  onChange={(e) => handleInputChange('personal', 'portfolio', e.target.value)}
                  disabled={!editing}
                />
              </Grid>
            </Grid>
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Job Preferences */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.2 }}
      >
        <Accordion>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <WorkIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Job Preferences</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            <Grid container spacing={3}>
              <Grid item xs={12} md={6}>
                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.preferences.remote_preference}
                      onChange={(e) => handleInputChange('preferences', 'remote_preference', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Prefer Remote Work"
                  sx={{ mb: 2 }}
                />
                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.preferences.relocation_willingness}
                      onChange={(e) => handleInputChange('preferences', 'relocation_willingness', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Willing to Relocate"
                  sx={{ mb: 2 }}
                />
                <FormControl fullWidth sx={{ mb: 2 }}>
                  <InputLabel>Experience Level</InputLabel>
                  <Select
                    value={settings.preferences.experience_level}
                    label="Experience Level"
                    onChange={(e) => handleInputChange('preferences', 'experience_level', e.target.value)}
                    disabled={!editing}
                  >
                    <MenuItem value="Entry-level">Entry-level</MenuItem>
                    <MenuItem value="Mid-level">Mid-level</MenuItem>
                    <MenuItem value="Senior">Senior</MenuItem>
                    <MenuItem value="Lead">Lead</MenuItem>
                    <MenuItem value="Manager">Manager</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} md={6}>
                <TextField
                  fullWidth
                  label="Minimum Salary"
                  type="number"
                  value={settings.preferences.salary_min}
                  onChange={(e) => handleInputChange('preferences', 'salary_min', parseInt(e.target.value))}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                  InputProps={{
                    startAdornment: <Typography sx={{ mr: 1 }}>$</Typography>,
                  }}
                />
                <TextField
                  fullWidth
                  label="Maximum Salary"
                  type="number"
                  value={settings.preferences.salary_max}
                  onChange={(e) => handleInputChange('preferences', 'salary_max', parseInt(e.target.value))}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                  InputProps={{
                    startAdornment: <Typography sx={{ mr: 1 }}>$</Typography>,
                  }}
                />
                <FormControl fullWidth>
                  <InputLabel>Job Types</InputLabel>
                  <Select
                    multiple
                    value={settings.preferences.job_types}
                    label="Job Types"
                    onChange={(e) => handleArrayChange('preferences', 'job_types', e.target.value as string[])}
                    disabled={!editing}
                    renderValue={(selected) => (
                      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                        {(selected as string[]).map((value) => (
                          <Chip key={value} label={value} size="small" />
                        ))}
                      </Box>
                    )}
                  >
                    <MenuItem value="Full-time">Full-time</MenuItem>
                    <MenuItem value="Part-time">Part-time</MenuItem>
                    <MenuItem value="Contract">Contract</MenuItem>
                    <MenuItem value="Freelance">Freelance</MenuItem>
                    <MenuItem value="Internship">Internship</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
            </Grid>
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Skills */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.3 }}
      >
        <Accordion>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <WorkIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Skills & Experience</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            <List>
              {settings.skills.map((skill, index) => (
                <ListItem key={index}>
                  <ListItemText
                    primary={skill.name}
                    secondary={`${skill.level} • ${skill.years} year(s)`}
                  />
                  {editing && (
                    <ListItemSecondaryAction>
                      <Button
                        size="small"
                        color="error"
                        onClick={() => handleRemoveSkill(skill.name)}
                      >
                        Remove
                      </Button>
                    </ListItemSecondaryAction>
                  )}
                </ListItem>
              ))}
            </List>

            {editing && (
              <Box sx={{ mt: 2, p: 2, border: '1px solid', borderColor: 'divider', borderRadius: 1 }}>
                <Typography variant="subtitle2" gutterBottom>
                  Add New Skill
                </Typography>
                <Grid container spacing={2} alignItems="center">
                  <Grid item xs={12} md={4}>
                    <TextField
                      fullWidth
                      label="Skill Name"
                      value={newSkill.name}
                      onChange={(e) => setNewSkill({ ...newSkill, name: e.target.value })}
                      size="small"
                    />
                  </Grid>
                  <Grid item xs={12} md={3}>
                    <FormControl fullWidth size="small">
                      <InputLabel>Level</InputLabel>
                      <Select
                        value={newSkill.level}
                        label="Level"
                        onChange={(e) => setNewSkill({ ...newSkill, level: e.target.value })}
                      >
                        <MenuItem value="Beginner">Beginner</MenuItem>
                        <MenuItem value="Intermediate">Intermediate</MenuItem>
                        <MenuItem value="Advanced">Advanced</MenuItem>
                        <MenuItem value="Expert">Expert</MenuItem>
                      </Select>
                    </FormControl>
                  </Grid>
                  <Grid item xs={12} md={3}>
                    <TextField
                      fullWidth
                      label="Years"
                      type="number"
                      value={newSkill.years}
                      onChange={(e) => setNewSkill({ ...newSkill, years: parseInt(e.target.value) })}
                      size="small"
                    />
                  </Grid>
                  <Grid item xs={12} md={2}>
                    <Button
                      fullWidth
                      variant="outlined"
                      onClick={handleAddSkill}
                      disabled={!newSkill.name.trim()}
                    >
                      Add
                    </Button>
                  </Grid>
                </Grid>
              </Box>
            )}
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Notifications */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.4 }}
      >
        <Accordion>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <NotificationsIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Notification Preferences</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            <Grid container spacing={2}>
              <Grid item xs={12} md={6}>
                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.notifications.email_notifications}
                      onChange={(e) => handleInputChange('notifications', 'email_notifications', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Email Notifications"
                />
                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.notifications.job_alerts}
                      onChange={(e) => handleInputChange('notifications', 'job_alerts', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Job Alerts"
                />
              </Grid>
              <Grid item xs={12} md={6}>
                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.notifications.application_updates}
                      onChange={(e) => handleInputChange('notifications', 'application_updates', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Application Updates"
                />
                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.notifications.scraping_reports}
                      onChange={(e) => handleInputChange('notifications', 'scraping_reports', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Scraping Reports"
                />
              </Grid>
            </Grid>
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Scraping Settings */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.5 }}
      >
        <Accordion>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center' }}>
              <SettingsIcon sx={{ mr: 1 }} />
              <Typography variant="h6">Scraping & Automation</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            <Grid container spacing={3}>
              <Grid item xs={12} md={6}>
                <FormControl fullWidth sx={{ mb: 2 }}>
                  <InputLabel>Enabled Job Boards</InputLabel>
                  <Select
                    multiple
                    value={settings.scraping.enabled_job_boards}
                    label="Enabled Job Boards"
                    onChange={(e) => handleArrayChange('scraping', 'enabled_job_boards', e.target.value as string[])}
                    disabled={!editing}
                    renderValue={(selected) => (
                      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 0.5 }}>
                        {(selected as string[]).map((value) => (
                          <Chip key={value} label={value} size="small" />
                        ))}
                      </Box>
                    )}
                  >
                    <MenuItem value="LinkedIn">LinkedIn</MenuItem>
                    <MenuItem value="Indeed">Indeed</MenuItem>
                    <MenuItem value="Glassdoor">Glassdoor</MenuItem>
                    <MenuItem value="Stack Overflow">Stack Overflow</MenuItem>
                    <MenuItem value="AngelList">AngelList</MenuItem>
                  </Select>
                </FormControl>

                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.scraping.auto_apply}
                      onChange={(e) => handleInputChange('scraping', 'auto_apply', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="Auto-apply to Jobs"
                  sx={{ mb: 2 }}
                />

                <FormControlLabel
                  control={
                    <Switch
                      checked={settings.scraping.cover_letter_generation}
                      onChange={(e) => handleInputChange('scraping', 'cover_letter_generation', e.target.checked)}
                      disabled={!editing}
                    />
                  }
                  label="AI Cover Letter Generation"
                />
              </Grid>
              <Grid item xs={12} md={6}>
                <TextField
                  fullWidth
                  label="Scraping Frequency (hours)"
                  type="number"
                  value={settings.scraping.scraping_frequency}
                  onChange={(e) => handleInputChange('scraping', 'scraping_frequency', parseInt(e.target.value))}
                  disabled={!editing}
                  sx={{ mb: 2 }}
                />
                <TextField
                  fullWidth
                  label="Max Jobs per Scrape"
                  type="number"
                  value={settings.scraping.max_jobs_per_scrape}
                  onChange={(e) => handleInputChange('scraping', 'max_jobs_per_scrape', parseInt(e.target.value))}
                  disabled={!editing}
                />
              </Grid>
            </Grid>
          </AccordionDetails>
        </Accordion>
      </motion.div>

      {/* Save Changes Alert */}
      {editing && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.3 }}
        >
          <Alert severity="info" sx={{ mt: 3 }}>
            You have unsaved changes. Click "Save Changes" to apply your updates.
          </Alert>
        </motion.div>
      )}
    </Box>
  );
};

export default Settings;
