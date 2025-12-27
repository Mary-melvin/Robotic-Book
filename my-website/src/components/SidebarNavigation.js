import React from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './SidebarNavigation.module.css';

const chapters = [
  { id: 'intro-to-physical-ai', title: 'Introduction to Physical AI', path: '/docs/intro-to-physical-ai' },
  { id: 'basics-humanoid-robotics', title: 'Basics of Humanoid Robotics', path: '/docs/basics-humanoid-robotics' },
  { id: 'ros2-fundamentals', title: 'ROS 2 Fundamentals', path: '/docs/ros2-fundamentals' },
  { id: 'digital-twin-simulation', title: 'Digital Twin Simulation', path: '/docs/digital-twin-simulation' },
  { id: 'vision-language-action', title: 'Vision-Language-Action Systems', path: '/docs/vision-language-action' },
  { id: 'capstone-ai-robot', title: 'Capstone: Simple AI-Robot Pipeline', path: '/docs/capstone-ai-robot' },
];

const SidebarNavigation = () => {
  return (
    <div className={styles.sidebar}>
      <div className={styles.sidebarContent}>
        <h3 className={styles.sidebarTitle}>Book Chapters</h3>
        <ul className={styles.chapterList}>
          {chapters.map((chapter) => (
            <li key={chapter.id} className={styles.chapterItem}>
              <Link to={useBaseUrl(chapter.path)} className={styles.chapterLink}>
                {chapter.title}
              </Link>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default SidebarNavigation;