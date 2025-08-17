import React from 'react';
import { Card, CardContent, Typography, Button, Box } from '@mui/material';
import { motion } from 'framer-motion';

interface QuickActionCardProps {
  title: string;
  description: string;
  actionText: string;
  icon: React.ReactNode;
  onClick: () => void;
  color?: 'primary' | 'secondary' | 'success' | 'warning' | 'error' | 'info';
}

const QuickActionCard: React.FC<QuickActionCardProps> = ({
  title,
  description,
  actionText,
  icon,
  onClick,
  color = 'primary'
}) => {
  const getColorValue = (color: string) => {
    const colors = {
      primary: '#1976d2',
      secondary: '#9c27b0',
      success: '#2e7d32',
      warning: '#ed6c02',
      error: '#d32f2f',
      info: '#0288d1'
    };
    return colors[color as keyof typeof colors] || colors.primary;
  };

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.3 }}
      whileHover={{ scale: 1.02 }}
      whileTap={{ scale: 0.98 }}
    >
      <Card
        sx={{
          height: '100%',
          background: `linear-gradient(135deg, ${getColorValue(color)}08 0%, ${getColorValue(color)}03 100%)`,
          border: `1px solid ${getColorValue(color)}20`,
          cursor: 'pointer',
          '&:hover': {
            boxShadow: `0 8px 25px ${getColorValue(color)}20`,
            transition: 'all 0.3s ease'
          }
        }}
        onClick={onClick}
      >
        <CardContent sx={{ textAlign: 'center', p: 3 }}>
          <Box
            sx={{
              width: 60,
              height: 60,
              borderRadius: '50%',
              background: `linear-gradient(135deg, ${getColorValue(color)}20 0%, ${getColorValue(color)}10 100%)`,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              margin: '0 auto 16px',
              color: getColorValue(color)
            }}
          >
            {icon}
          </Box>
          
          <Typography variant="h6" component="h3" gutterBottom sx={{ fontWeight: 'medium' }}>
            {title}
          </Typography>
          
          <Typography variant="body2" color="text.secondary" sx={{ mb: 2, minHeight: 40 }}>
            {description}
          </Typography>
          
          <Button
            variant="contained"
            size="small"
            sx={{
              background: `linear-gradient(135deg, ${getColorValue(color)} 0%, ${getColorValue(color)}dd 100%)`,
              '&:hover': {
                background: `linear-gradient(135deg, ${getColorValue(color)}dd 0%, ${getColorValue(color)} 100%)`,
              }
            }}
          >
            {actionText}
          </Button>
        </CardContent>
      </Card>
    </motion.div>
  );
};

export default QuickActionCard;
