import React from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './Footer.module.css';

const Footer = () => {
  return (
    <footer className={styles.footer}>
      <div className={styles.footerContainer}>
        <div className={styles.footerSection}>
          <h4 className={styles.footerTitle}>Book Chapters</h4>
          <ul className={styles.footerLinks}>
            <li><Link to={useBaseUrl('/docs/intro-to-physical-ai')}>Introduction to Physical AI</Link></li>
            <li><Link to={useBaseUrl('/docs/basics-humanoid-robotics')}>Basics of Humanoid Robotics</Link></li>
            <li><Link to={useBaseUrl('/docs/ros2-fundamentals')}>ROS 2 Fundamentals</Link></li>
            <li><Link to={useBaseUrl('/docs/digital-twin-simulation')}>Digital Twin Simulation</Link></li>
            <li><Link to={useBaseUrl('/docs/vision-language-action')}>Vision-Language-Action Systems</Link></li>
            <li><Link to={useBaseUrl('/docs/capstone-ai-robot')}>Capstone: Simple AI-Robot Pipeline</Link></li>
          </ul>
        </div>

        <div className={styles.footerSection}>
          <h4 className={styles.footerTitle}>Resources</h4>
          <ul className={styles.footerLinks}>
            <li><Link to={useBaseUrl('/blog')}>Blog</Link></li>
            <li><Link to={useBaseUrl('/search')}>Search</Link></li>
            <li><a href="https://github.com" target="_blank" rel="noopener noreferrer">GitHub</a></li>
            <li><a href="https://discord.com" target="_blank" rel="noopener noreferrer">Community</a></li>
          </ul>
        </div>

        <div className={styles.footerSection}>
          <h4 className={styles.footerTitle}>Legal</h4>
          <ul className={styles.footerLinks}>
            <li><a href="#">Privacy Policy</a></li>
            <li><a href="#">Terms of Service</a></li>
            <li><a href="#">Accessibility</a></li>
          </ul>
        </div>
      </div>

      <div className={styles.footerBottom}>
        <p className={styles.copyright}>
          &copy; {new Date().getFullYear()} Physical AI & Humanoid Robotics Book. All rights reserved.
        </p>
        <p className={styles.tagline}>
          Created with Docusaurus
        </p>
      </div>
    </footer>
  );
};

export default Footer;