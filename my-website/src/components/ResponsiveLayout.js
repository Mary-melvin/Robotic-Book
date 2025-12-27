import React from 'react';
import clsx from 'clsx';
import styles from './ResponsiveLayout.module.css';

const ResponsiveLayout = ({ children, className }) => {
  return (
    <div className={clsx(styles.responsiveLayout, className)}>
      {children}
    </div>
  );
};

export default ResponsiveLayout;